"""FIRST NOTE badge presentation.

Writes one 1024x1024 PNG to /output/entry.png: a framed Detail Passport
card whose subject is the FIRST NOTE stamp, with the entrant name, the
Prelude Pass number and the personal 8-note melody set large and legible,
plus pointer annotations naming each detail. Pure stdlib: the PNG is
encoded by hand (zlib) and text is a 5x7 bitmap font scaled up, so the
program runs in the grader sandbox with nothing installed.
"""
import os, struct, zlib

# --- 5x7 bitmap font (rows top->bottom, '#' = ink) ---
FONT = {
 'A': [".###.","#...#","#...#","#####","#...#","#...#","#...#"],
 'B': ["####.","#...#","#...#","####.","#...#","#...#","####."],
 'C': [".####","#....","#....","#....","#....","#....",".####"],
 'D': ["###..","#..#.","#...#","#...#","#...#","#..#.","###.."],
 'E': ["#####","#....","#....","####.","#....","#....","#####"],
 'F': ["#####","#....","#....","####.","#....","#....","#...."],
 'G': [".####","#....","#....","#.###","#...#","#...#",".###."],
 'H': ["#...#","#...#","#...#","#####","#...#","#...#","#...#"],
 'I': ["#####","..#..","..#..","..#..","..#..","..#..","#####"],
 'K': ["#...#","#..#.","#.#..","##...","#.#..","#..#.","#...#"],
 'L': ["#....","#....","#....","#....","#....","#....","#####"],
 'M': ["#...#","##.##","#.#.#","#.#.#","#...#","#...#","#...#"],
 'N': ["#...#","##..#","##..#","#.#.#","#..##","#..##","#...#"],
 'O': [".###.","#...#","#...#","#...#","#...#","#...#",".###."],
 'P': ["####.","#...#","#...#","####.","#....","#....","#...."],
 'R': ["####.","#...#","#...#","####.","#.#..","#..#.","#...#"],
 'S': [".####","#....","#....",".###.","....#","....#","####."],
 'T': ["#####","..#..","..#..","..#..","..#..","..#..","..#.."],
 'U': ["#...#","#...#","#...#","#...#","#...#","#...#",".###."],
 'V': ["#...#","#...#","#...#","#...#","#...#",".#.#.","..#.."],
 'W': ["#...#","#...#","#...#","#.#.#","#.#.#","##.##","#...#"],
 'X': ["#...#",".#.#.","..#..","..#..","..#..",".#.#.","#...#"],
 'Y': ["#...#","#...#",".#.#.","..#..","..#..","..#..","..#.."],
 '0': [".###.","#...#","#..##","#.#.#","##..#","#...#",".###."],
 '1': ["..#..",".##..","..#..","..#..","..#..","..#..",".###."],
 '2': [".###.","#...#","....#","...#.","..#..",".#...","#####"],
 '3': [".###.","#...#","....#","..##.","....#","#...#",".###."],
 '4': ["...#.","..##.",".#.#.","#..#.","#####","...#.","...#."],
 '5': ["#####","#....","####.","....#","....#","#...#",".###."],
 '6': [".###.","#....","#....","####.","#...#","#...#",".###."],
 '7': ["#####","....#","...#.","..#..","..#..","..#..","..#.."],
 '8': [".###.","#...#","#...#",".###.","#...#","#...#",".###."],
 '9': [".###.","#...#","#...#",".####","....#","....#",".###."],
 '-': [".....",".....",".....","#####",".....",".....","....."],
 '.': [".....",".....",".....",".....",".....",".##..",".##.."],
 ':': [".....",".##..",".##..",".....",".##..",".##..","....."],
 '/': ["....#","...#.","...#.","..#..",".#...",".#...","#...."],
 "'": ["..#..","..#..",".#...",".....",".....",".....","....."],
 '(': ["...#.","..#..",".#...",".#...",".#...","..#..","...#."],
 ')': [".#...","..#..","...#.","...#.","...#.","..#..",".#..."],
 '!': ["..#..","..#..","..#..","..#..","..#..",".....","..#.."],
 ' ': [".....",".....",".....",".....",".....",".....","....."],
}

W = H = 1024
px = bytearray(W * H * 3)

def setpx(x, y, rgb):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i+3] = bytes(rgb)

def rect(x0, y0, x1, y1, rgb):
    for y in range(max(0, y0), min(H, y1)):
        row = y * W * 3
        for x in range(max(0, x0), min(W, x1)):
            i = row + x * 3
            px[i:i+3] = bytes(rgb)

def rrect(x0, y0, x1, y1, r, rgb, fill=None):
    # border band of a rounded rect; optionally filled
    for y in range(y0, y1):
        for x in range(x0, x1):
            dx = max(x0 + r - x, 0, x - (x1 - 1 - r))
            dy = max(y0 + r - y, 0, y - (y1 - 1 - r))
            d2 = dx * dx + dy * dy
            inside = x >= x0 + r and x < x1 - r or y >= y0 + r and y < y1 - r or d2 <= r * r
            if fill is not None and inside:
                setpx(x, y, fill)
            elif inside and not (x >= x0 + r and x < x1 - r and y >= y0 + r and y < y1 - r) and d2 > (r - 3) ** 2:
                setpx(x, y, rgb)

def disc(cx, cy, r, rgb):
    for y in range(cy - r, cy + r + 1):
        for x in range(cx - r, cx + r + 1):
            if (x - cx) ** 2 + (y - cy) ** 2 <= r * r:
                setpx(x, y, rgb)

def ring(cx, cy, r, t, rgb):
    for y in range(cy - r - t, cy + r + t + 1):
        for x in range(cx - r - t, cx + r + t + 1):
            d = (x - cx) ** 2 + (y - cy) ** 2
            if (r - t) ** 2 <= d <= r * r:
                setpx(x, y, rgb)

def line(x0, y0, x1, y1, rgb, t=3):
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    for s in range(steps + 1):
        x = round(x0 + (x1 - x0) * s / steps)
        y = round(y0 + (y1 - y0) * s / steps)
        disc(x, y, t // 2, rgb)

def text(s, x, y, scale, rgb, align="left"):
    s = s.upper()
    w = len(s) * 6 * scale - scale
    if align == "center":
        x -= w // 2
    elif align == "right":
        x -= w
    for ch in s:
        g = FONT.get(ch, FONT[' '])
        for row in range(7):
            grow = g[row]
            for col in range(5):
                if grow[col] == '#':
                    rect(x + col * scale, y + row * scale,
                         x + (col + 1) * scale, y + (row + 1) * scale, rgb)
        x += 6 * scale
    return w

def note(cx, cy, rgb, colr):
    # eighth note: filled head, stem up, flag
    for yy in range(cy - 9, cy + 10):
        for xx in range(cx - 13, cx + 14):
            if ((xx - cx) / 13.0) ** 2 + ((yy - cy) / 9.0) ** 2 <= 1.0:
                setpx(xx, yy, rgb)
    rect(cx + 10, cy - 52, cx + 15, cy + 2, rgb)
    for yy in range(cy - 52, cy - 30):
        setpx(cx + 15 + (yy - (cy - 52)) // 2, yy, rgb)
        setpx(cx + 16 + (yy - (cy - 52)) // 2, yy, rgb)

# --- palette ---
BG_TOP, BG_BOT = (13, 17, 26), (23, 30, 46)
CARD, CARD_EDGE = (24, 31, 46), (64, 84, 130)
GOLD, GOLD_D = (245, 197, 66), (120, 92, 20)
INK, DIM, WHITE = (232, 238, 250), (150, 166, 200), (255, 255, 255)
ACCENT, CORAL = (96, 200, 255), (255, 141, 110)
SEAL_IN = (38, 32, 12)

for y in range(H):
    t = y / (H - 1)
    c = tuple(round(BG_TOP[i] + (BG_BOT[i] - BG_TOP[i]) * t) for i in range(3))
    rect(0, y, W, y + 1, c)

# card: the Detail Passport panel
rrect(92, 104, 932, 920, 30, CARD_EDGE, fill=CARD)
rect(92, 104, 932, 112, GOLD)
text("DETAIL PASSPORT", 140, 140, 4, DIM)
text("SYMPHONY PRELUDE", 884, 140, 4, DIM, align="right")

# the FIRST NOTE stamp: double gold ring, big and unmistakable
cx, cy = 512, 378
disc(cx, cy, 158, SEAL_IN)
ring(cx, cy, 158, 7, GOLD)
ring(cx, cy, 136, 3, GOLD_D)
for a in range(0, 360, 30):  # tick marks around the seal
    import math
    x0 = round(cx + 168 * math.cos(math.radians(a))); y0 = round(cy + 168 * math.sin(math.radians(a)))
    x1 = round(cx + 182 * math.cos(math.radians(a))); y1 = round(cy + 182 * math.sin(math.radians(a)))
    line(x0, y0, x1, y1, GOLD, 4)
text("FIRST", cx, cy - 61, 8, GOLD, "center")
text("NOTE", cx, cy + 5, 8, GOLD, "center")
text("SOUNDCHECK - PRELUDE", cx, cy + 196, 3, GOLD_D, "center")

# name, pass number, melody: large, in order under the stamp, each tagged
text("ENTRANT NAME", 512, 600, 3, CORAL, "center")
text("RUDI-PRATAMA-2", 512, 626, 7, WHITE, "center")
rect(392, 682, 632, 687, CORAL)
text("PRELUDE PASS NUMBER", 512, 698, 3, CORAL, "center")
text("PRELUDE PASS NO. 0042", 512, 724, 5, ACCENT, "center")
rect(362, 766, 662, 771, CORAL)

text("8-NOTE MELODY", 512, 782, 4, DIM, "center")
melody = [(196, 6, "C4"), (292, 10, "E4"), (388, 14, "G4"), (484, 18, "B4"),
          (580, 16, "A4"), (676, 14, "G4"), (772, 10, "E4"), (868, 6, "C5")]
for row in range(2, 7):  # staff lines
    rect(150, 820 + row * 4, 874, 822 + row * 4, (58, 70, 102))
for x, dy, nm in melody:
    note(x, 840 - dy * 2, WHITE, GOLD)
    text(nm, x, 878, 3, GOLD, "center")

# caption + pointer annotations (label sits beside its target)
text("FIRST NOTE STAMP EARNED ON SOUNDCHECK", 512, 952, 3, DIM, "center")
text("NAME", 740, 640, 4, CORAL)
line(700, 652, 716, 652, CORAL, 3)
text("PASS NUMBER", 740, 736, 4, CORAL)

def write_png(path):
    raw = bytearray()
    stride = W * 3
    for y in range(H):
        raw.append(0)
        raw += px[y * stride:(y + 1) * stride]
    def chunk(tag, data):
        c = struct.pack(">I", len(data)) + tag + data
        return c + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)
    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(bytes(raw), 9))
    png += chunk(b"IEND", b"")
    with open(path, "wb") as f:
        f.write(png)
    return len(png)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, "entry.png")
size = write_png(path)
assert 0 < size <= 1048576, size
print(f"wrote {path}: {size} bytes, {W}x{H}")
