import re
import sys
from pathlib import Path

REPO = Path(sys.argv[1])
OUT = Path(sys.argv[2])
SOURCES = [
    (None, REPO / "rust-modules/gfx/src/gfx/tokens.rs"),
    (None, REPO / "rust-modules/ui/src/theme.rs"),
    ("consts", REPO / "rust-modules/ui/src/consts.rs"),
    ("decision_alert", REPO / "rust-modules/ui/src/decision_alert.rs"),
    ("text_style", REPO / "rust-modules/media/src/player/text_style.rs"),
    ("search", REPO / "rust-modules/screens/src/search/layout.rs"),
    ("widgets", REPO / "rust-modules/ui/src/widgets.rs"),
]
DECL = re.compile(
    r"^(?P<indent>\s*)(?P<pub>pub(\([a-z]+\))? )?const (?P<name>[A-Z0-9_]+): *"
    r"(?P<ty>\[f32; *[34]\]|f32|c_int|i32|u32) *= *(?P<expr>.+?);\s*(//.*)?$"
)
MOD_OPEN = re.compile(r"^pub mod (?P<mod>[a-z_]+) *\{")


def collect():
    decls = []
    for prefix, path in SOURCES:
        module = prefix
        rel = path.relative_to(REPO).as_posix()
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            opened = MOD_OPEN.match(line)
            if opened and prefix is None:
                module = opened["mod"]
                continue
            if module and prefix is None and line.startswith("}"):
                module = None
                continue
            found = DECL.match(line)
            if not found:
                continue
            if prefix is None and module and not found["indent"]:
                module = None
            if prefix is not None and found["indent"]:
                continue
            key = f"{module}.{found['name']}" if module else found["name"]
            if any(d["key"] == key for d in decls):
                continue
            decls.append({
                "key": key,
                "module": module,
                "name": found["name"],
                "public": bool(found["pub"]),
                "ty": found["ty"].replace(" ", ""),
                "expr": found["expr"],
                "where": f"{rel}:{number}",
            })
    return decls


def rgb8(r, g, b):
    return (r / 255.0, g / 255.0, b / 255.0, 1.0)


def with_a(c, a):
    return (c[0], c[1], c[2], a)


def mix(a, b, t):
    return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t, a[3])


def to_python(expr, module):
    text = re.sub(r"\bas (f32|i32|c_int|u8|u32)\b", "", expr)
    for qualifier in ("crate::", "super::", "plx_gfx::gfx::tokens::", "plx_ui::theme::", "crate::theme::", "theme::"):
        text = text.replace(qualifier, "")
    text = re.sub(r"\b([a-z_]+)::([A-Z0-9_]+)\b", r"\1__\2", text)
    stripped = text.strip()
    if stripped.startswith("[") and stripped.endswith("]"):
        text = "(" + stripped[1:-1] + ",)"

    def name(match):
        word = match.group(0)
        if module and f"{module}__{word}" in ENV:
            return f"{module}__{word}"
        return word

    return re.sub(r"\b[A-Z][A-Z0-9_]*\b", name, text)


ENV = {}


def resolve(decls):
    functions = {
        "rgb8": rgb8,
        "with_a": with_a,
        "mix": mix,
        "scrim": lambda a: with_a(ENV["SCRIM_INK"] + (1.0,), a),
        "scrim_black": lambda a: with_a(ENV["SCRIM_BLACK_INK"] + (1.0,), a),
        "live_scrim": lambda a: with_a(ENV["NEUTRAL_950"], a),
    }
    pending = list(decls)
    while pending:
        progressed = False
        for decl in list(pending):
            slot = decl["key"].replace(".", "__")
            try:
                value = eval(to_python(decl["expr"], decl["module"]), {"__builtins__": {}}, {**functions, **ENV})
            except Exception:
                continue
            if isinstance(value, list):
                value = tuple(value)
            ENV[slot] = value
            decl["value"] = value
            pending.remove(decl)
            progressed = True
        if not progressed:
            break
    return pending


def css_name(decl):
    base = decl["name"].lower().replace("_", "-")
    if decl["ty"].startswith("[f32;4]"):
        prefix = "c" if decl["public"] else "p"
        return f"--{prefix}-{base}"
    if decl["module"]:
        return f"--{decl['module'].replace('_', '-')}-{base}"
    return f"--n-{base}"


def css_value(decl):
    value = decl["value"]
    if decl["ty"] == "[f32;4]":
        r, g, b, a = value
        return f"rgba({round(r * 255)}, {round(g * 255)}, {round(b * 255)}, {round(a, 4)})"
    if isinstance(value, tuple):
        return None
    return f"{round(float(value), 4):g}"


def main():
    decls = collect()
    unresolved = resolve(decls)
    lines = [":root {"]
    rows = ["| variable | source |", "|---|---|"]
    count = 0
    for decl in decls:
        if "value" not in decl:
            continue
        value = css_value(decl)
        if value is None:
            continue
        lines.append(f"  {css_name(decl)}: {value};")
        rows.append(f"| `{css_name(decl)}` | `{decl['where']}` |")
        count += 1
    lines.append("}")
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "tokens.css").write_text("\n".join(lines) + "\n", encoding="utf-8")
    (OUT / "tokens-sources.md").write_text(
        "# Where each token comes from\n\nGenerated from the PlxNative tree; every value is read, not typed.\n\n"
        + "\n".join(rows) + "\n",
        encoding="utf-8",
    )
    print(f"{count} tokens written; {len(unresolved)} declarations not resolved")
    for decl in unresolved:
        print(f"  unresolved {decl['key']} = {decl['expr']} ({decl['where']})")


main()
