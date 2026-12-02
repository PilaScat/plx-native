import sys
from pathlib import Path
from PIL import Image, ImageFilter

source = Path(sys.argv[1])
target = Path(sys.argv[2])
img = Image.open(source).convert("RGB")
width, height = img.size
busy = [(80, 90, 900, 270), (930, 120, 1840, 810)]
cols, rows = 24, 14
cell_w, cell_h = width / cols, height / rows
grid = [[None] * cols for _ in range(rows)]
pixels = img.load()


def clean(x, y):
    return not any(x0 <= x < x1 and y0 <= y < y1 for x0, y0, x1, y1 in busy)


for r in range(rows):
    for c in range(cols):
        total, count = [0, 0, 0], 0
        for y in range(int(r * cell_h), int((r + 1) * cell_h), 4):
            for x in range(int(c * cell_w), int((c + 1) * cell_w), 4):
                if clean(x, y):
                    p = pixels[x, y]
                    total = [total[i] + p[i] for i in range(3)]
                    count += 1
        if count:
            grid[r][c] = tuple(t / count for t in total)

while any(cell is None for row in grid for cell in row):
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] is not None:
                continue
            near = [grid[rr][cc] for rr, cc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1))
                    if 0 <= rr < rows and 0 <= cc < cols and grid[rr][cc] is not None]
            if near:
                grid[r][c] = tuple(sum(n[i] for n in near) / len(near) for i in range(3))

small = Image.new("RGB", (cols, rows))
for r in range(rows):
    for c in range(cols):
        small.putpixel((c, r), tuple(round(v) for v in grid[r][c]))
haze = small.resize((width, height), Image.BICUBIC).filter(ImageFilter.GaussianBlur(48))
haze.save(target)
print(target, haze.size)
