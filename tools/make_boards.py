import sys
from html import escape
from pathlib import Path

ROOT = Path(sys.argv[1])
BOARDS = ROOT / "boards"
CHEV = '<svg class="chev" viewBox="0 0 12 20"><path d="M2 2l8 8-8 8"/></svg>'
PEOPLE = ('<svg class="glyph" viewBox="0 0 26 26"><circle cx="9" cy="9" r="4"/><path d="M2 22c0-4 3-7 7-7s7 3 7 7"/>'
          '<circle cx="19" cy="8" r="3"/><path d="M18 14c4 0 7 3 7 7"/></svg>')
INFO = '<svg class="glyph" viewBox="0 0 26 26"><circle cx="13" cy="13" r="10"/><path d="M13 12v7M13 8v0.5"/></svg>'
CODE = "K7M-Q2X"


def row(label, value="", focus=False, chevron=False, danger=False, badge=""):
    classes = "row" + (" focus" if focus else "") + (" danger" if danger else "")
    parts = [f'<span class="label">{escape(label)}</span>']
    if badge:
        parts.insert(1, f'<span class="badge">{escape(badge)}</span>')
    if value:
        parts.append(f'<span class="value">{escape(value)}</span>')
    if chevron:
        parts.append(CHEV)
    return f'<div class="{classes}">{"".join(parts)}</div>'


def info(title, sub):
    return f'<div class="row info"><span class="label">{escape(title)}</span><span class="sub">{escape(sub)}</span></div>'


def section(text):
    return f'<div class="section">{escape(text)}</div>'


SEP = '<div class="separator"></div>'


def page_body(crumb, title, copy, column, code_block=None):
    left = [f'<div class="crumb">{CHEV}<span>{escape(crumb)}</span></div>',
            f'<div class="route-title">{escape(title)}</div>']
    copy_top = 214
    if code_block:
        label, status = code_block
        left.append(
            '<div style="position:absolute;left:96px;top:214px;display:flex;flex-direction:column;gap:8px">'
            f'<div class="section" style="padding-left:0;margin:0">{escape(label)}</div>'
            f'<div class="code" style="font-size:calc(var(--size-hero) * 1px);line-height:1">{CODE}</div>'
            f'<div class="status" style="margin-top:6px">{escape(status)}</div></div>')
        copy_top = 410
    paras = "".join(f'<p class="{"quiet" if quiet else ""}">{escape(text)}</p>' for text, quiet in copy)
    left.append(f'<div class="route-copy" style="top:{copy_top}px">{paras}</div>')
    return "".join(left) + f'<div class="column">{"".join(column)}</div>'


def alert(title, paras, answers):
    body = "".join(f'<p class="{"quiet" if quiet else ""}">{escape(text)}</p>' for text, quiet in paras)
    buttons = "".join(
        f'<div class="button{" focus" if focus else ""}{" danger" if danger else ""}">{escape(label)}</div>'
        for label, focus, danger in answers)
    return (f'<div class="dim-decision"></div><div class="alert"><h2>{escape(title)}</h2>'
            f'<div class="body">{body}</div><div class="answers">{buttons}</div></div>')


def hud_line(glyph, text):
    return f'<div class="hud-line">{glyph}<span>{escape(text)}</span></div>'


def captions(*lines):
    return '<div class="captions">' + "".join(f"<p>{escape(line)}</p>" for line in lines) + "</div>"


def panel(width, content, menu=False):
    return f'<div class="dim-player"></div><div class="panel{" menu" if menu else ""}" style="width:{width}px">{"".join(content)}</div>'


def write(number, slug, title, shot, body):
    html = ("<!doctype html><html lang=\"en\"><head><meta charset=\"utf-8\">"
            f"<title>{number:02d} · {escape(title)}</title>"
            '<link rel="stylesheet" href="../tokens.css"><link rel="stylesheet" href="../base.css"></head>'
            f"<body style=\"background-image: url('../grounds/{shot}')\">{body}</body></html>\n")
    (BOARDS / f"{number:02d}-{slug}.html").write_text(html, encoding="utf-8")


BOARDS.mkdir(parents=True, exist_ok=True)
for old in BOARDS.glob("*.html"):
    old.unlink()

account_menu = (
    '<div class="dim-compact"></div>'
    '<div class="menu-card" style="left:97px;top:55px;width:360px">'
    + section("Account")
    + row("Change profile", chevron=True)
    + row("Watch Party", focus=True, chevron=True)
    + row("Settings", chevron=True)
    + SEP
    + row("Sign out")
    + "</div>")
write(1, "door-account-menu", "Door: account menu", "wp-home.png", account_menu)

def more_rows(value):
    return [
        row("Quality", "Auto · Original", chevron=True),
        row("Playback speed", "Normal", chevron=True),
        row("Watch Party", value, focus=True, chevron=True),
        SEP, section("Options"),
        row("Stats for nerds", "Off"),
    ]


write(2, "door-player-menu-in-room", "Door: player menu, in a room", "player.png", panel(500, more_rows("3 in room"), menu=True))
write(3, "door-player-menu-no-room", "Door: player menu, not in a room", "player.png", panel(500, more_rows(""), menu=True))

waiting = [
    section("Watch Party"),
    f'<div style="padding:4px 20px 6px"><div class="code" style="font-size:calc(var(--size-display) * 1px)">{CODE}</div></div>',
    '<div class="status" style="padding:0 20px 8px"><span class="dot"></span><span>Connected · waiting for people</span></div>',
    '<div class="note">On PlxNative or Plezy, others choose Watch Party, then Join room, and enter this code.</div>',
    SEP, section("People · 2"),
    row("Sam (you)", badge="HOST"),
    row("Anna", "Joining…", focus=True),
    SEP,
    row("End room", danger=True),
]
write(4, "panel-waiting", "Room panel over the player: waiting for people", "player.png", panel(540, waiting))

active = [
    section(f"Watch Party · {CODE}"),
    '<div class="status" style="padding:0 20px 8px"><span class="dot"></span><span>Connected · you control playback</span></div>',
    SEP, section("People · 3"),
    row("Sam (you)", "Playing", badge="HOST"),
    row("Anna", "Playing"),
    row("Ben", "Make host", focus=True, chevron=True),
    SEP, section("Room"),
    row("Let everyone control", "Off"),
    row("Lock room", "Off"),
    row("End room", danger=True),
]
write(5, "panel-active-host", "Room panel over the player: active room, host controls", "player.png", panel(560, active))

outside = page_body(
    "Home", "Watch Party",
    [("Start a room for what you watch next. People on PlxNative or Plezy join it with its code.", False),
     ("Rooms use the public Open Watch Party relays. People in the room see you as Sam.", True)],
    [section("Room"), row("Create room", focus=True), row("Join room", chevron=True)])
write(6, "page-outside-room", "Watch Party page: outside a room", "haze.png", outside)

host_page = page_body(
    "Home", "Watch Party",
    [("Ben becomes the host and controls playback for everyone. OK asks first.", False)],
    [section("Now playing"), info("Sintel · 2010", "It didn't open here. The room is at 7:26."),
     row("Watch with the room", chevron=True),
     SEP, section("People · 3"),
     row("Sam (you)", "Not watching", badge="HOST"),
     row("Anna", "Playing"),
     row("Ben", "Make host", focus=True, chevron=True),
     SEP, row("Leave room"), row("End room", danger=True)],
    code_block=("Room code", "You're the host · connected"))
write(7, "page-in-room-host", "Watch Party page: in a room, as host", "haze.png", host_page)

mismatch_page = page_body(
    "Home", "Watch Party",
    [("The room is watching Sintel, 14:48 long. Your closest copy runs 12:34.", False)],
    [section("Now playing"), info("Sintel · 2010", "Your copy is 2 min 14 s shorter than the room's video. It may be another cut or version."),
     row("Play anyway", focus=True), row("Choose another copy", chevron=True), row("Don't play"),
     SEP, section("People · 3"),
     row("Anna", "Playing", badge="HOST"), row("Ben", "Playing"), row("Sam (you)", "Choosing")],
    code_block=("Room code", "Hosted by Anna · host controls playback"))
write(8, "page-mismatch", "Watch Party page: a copy of a different length", "haze.png", mismatch_page)

choose_page = page_body(
    "Watch Party", "Choose a copy",
    [("No copy of Sintel (2010) turned up in your libraries. Pick one yourself, or search again.", False),
     ("The room's video is 14:48 long.", True)],
    [section("From your libraries"),
     row("Spring", "2019 · Films", focus=True), row("Sprite Fright", "2021 · Films"), row("Charge", "2022 · Films"),
     SEP, row("Search again")])
write(9, "page-choose-a-copy", "Watch Party page: no copy, choose a copy", "haze.png", choose_page)

keys = [list("1234567890"), list("QWERTYUIOP"), list("ASDFGHJKL"), list("ZXCVBNM")]
keyboard = '<div class="keyboard">' + "".join(
    "<div>" + "".join(f'<span{" class=\"on\"" if key == "Z" else ""}>{key}</span>' for key in line) + "</div>"
    for line in keys) + '<div><span class="wide">Space</span><span>⌫</span><span class="wide">Done</span></div>' \
    + '<div class="tag">The TV&#39;s own keyboard: webOS draws it</div></div>'
codebox = ('<div class="codebox">' + "".join(
    f'<span{" class=\"bad\"" if i == 5 else ""}>{c}</span>' + ('<i></i>' if i == 2 else "")
    for i, c in enumerate("K7MQ2Z")) + "</div>")
join_page = page_body(
    "Watch Party", "Join room",
    [("Type the 6-character code from the host. Number keys on the remote type digits, and the sixth character joins.", False)],
    [section("Room code"), codebox,
     '<div class="error">No room has that code. It may have ended.</div>'])
write(10, "page-join-room-error", "Join room: TV keyboard up, no such room", "haze.png", join_page + keyboard)

lines = ("The dragon came back last night.", "We should go before dark.")
write(11, "hud-event-paused", "HUD with subtitles: Anna paused", "player.png", captions(*lines) + hud_line(PEOPLE, "Anna paused"))
write(12, "hud-host-only", "HUD with subtitles: only the host controls", "player.png", captions(*lines) + hud_line(INFO, "Only the host can control playback"))
busy = ('<div class="clone" style="left:998px;top:910px;width:28px;height:32px;background-image:url(\'../grounds/player.png\');background-position:-1034px -910px"></div>'
        '<div class="spinner" style="left:1000px;top:915px"></div>')
write(13, "hud-waiting", "HUD with subtitles: waiting for Anna", "player.png", captions(*lines) + busy + hud_line(PEOPLE, "Waiting for Anna…"))

privacy = alert(
    "Before your first room",
    [("Watch Party runs on the public Open Watch Party relays. The relay sees your IP address, kept in memory only, your name, your state in the room and what the room is watching.", False),
     ("People in the room see you as Sam.", False),
     ("Privacy notice: openwatch.party/privacy", True)],
    [("Not now", True, False), ("Continue", False, False)])
write(14, "prompt-privacy", "One-time privacy notice", "haze.png", outside + privacy)

write(15, "prompt-host-leaves", "Host presses Back in the player", "player.png", alert(
    "Stop for everyone?",
    [("You're the host. Leaving playback stops Sintel for everyone in the room.", False),
     ("To leave it playing, make someone else the host first.", True)],
    [("Keep watching", True, False), ("Leave", False, True)]))

guest_page = page_body(
    "Home", "Watch Party",
    [("You left playback. The room is still watching Sintel, and this opens it at the room's position.", False)],
    [section("Now playing"), info("Sintel · 2010", "Your copy · 14:48 · the room is at 7:26"),
     row("Watch with the room", focus=True, chevron=True),
     SEP, section("People · 3"),
     row("Anna", "Playing", badge="HOST"), row("Ben", "Playing"), row("Sam (you)", "Not watching"),
     SEP, row("Leave room")],
    code_block=("Room code", "Hosted by Anna · host controls playback"))
write(16, "page-guest-way-back", "Guest after Back: the way back", "haze.png", guest_page)

write(17, "prompt-duration-mismatch", "Duration mismatch", "player.png", alert(
    "Your copy is a different length",
    [("Your closest copy is 2 min 14 s shorter than the room's video. It may be another cut or version.", False),
     ("Another copy can be chosen on the Watch Party page.", True)],
    [("Play anyway", True, False), ("Don't play", False, False)]))

write(18, "prompt-room-ended", "End of room", "player.png", alert(
    "The host ended the room",
    [("Anna ended the Watch Party. Sintel stays here, paused at 7:26, and plays on its own.", False)],
    [("OK", True, False)]))

write(19, "hud-back-new-host", "Back from the background: a new host", "player.png", hud_line(PEOPLE, "Ben is now the host"))

write(20, "prompt-room-gone-rejoin", "Back from the background: the room is gone", "player.png", alert(
    "The room is gone",
    [(f"Room {CODE} ended while PlxNative was in the background.", False),
     ("Rejoin opens a room with the same code, so the others can find you again.", True)],
    [("Rejoin", True, False), ("Not now", False, False)]))

print(len(list(BOARDS.glob("*.html"))), "boards")
