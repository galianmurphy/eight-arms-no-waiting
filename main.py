# Entry: "Eight Arms, No Waiting" - a focused octopus in a chef
# headband running a ramen counter alone: one arm ladles broth,
# one lifts noodles, one cracks an egg, one waves a finished
# bowl to the counter, the rest stir, chop and ring the bell.
# Steam curls, hanging lanterns, three stools, no text.
# Standard library only, writes /output/entry.png (1024x1024).
# Locally: MAKEFUN_OUTPUT_DIR=out python3 main.py
import math
import os
import struct
import zlib

W = H = 1024
px = bytearray(W * H * 3)


def span(y, x0, x1, c):
    y = int(y)
    x0 = max(0, int(x0))
    x1 = min(W - 1, int(x1))
    if x1 < x0 or not (0 <= y < H):
        return
    i = (y * W + x0) * 3
    px[i:i + (x1 - x0 + 1) * 3] = bytes(c) * (x1 - x0 + 1)


def rect(x0, y0, x1, y1, c):
    for y in range(int(y0), int(y1) + 1):
        span(y, x0, x1, c)


def ellipse(cx, cy, rx, ry, c):
    for y in range(int(cy - ry), int(cy + ry) + 1):
        t = (y - cy) / ry
        if abs(t) <= 1:
            dx = rx * math.sqrt(1 - t * t)
            span(y, cx - dx, cx + dx, c)


def disc(cx, cy, r, c):
    ellipse(cx, cy, r, r, c)


def line(x0, y0, x1, y1, w, c):
    steps = int(max(abs(x1 - x0), abs(y1 - y0))) + 1
    for i in range(steps + 1):
        t = i / steps
        disc(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, w, c)


def curve(points, w, c):
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        line(x0, y0, x1, y1, w, c)


def bowl(cx, cy, r, body, rim):
    ellipse(cx, cy, r, r * 0.42, body)
    ellipse(cx, cy - r * 0.18, r, r * 0.30, rim)
    ellipse(cx, cy - r * 0.20, r * 0.86, r * 0.24, (246, 196, 110))
    for dx in (-0.4, 0.0, 0.4):
        ellipse(cx + dx * r, cy - r * 0.22, r * 0.20, r * 0.09,
                (250, 222, 150))
    disc(cx + r * 0.45, cy - r * 0.26, r * 0.16, (255, 250, 240))
    disc(cx + r * 0.45, cy - r * 0.26, r * 0.08, (248, 168, 52))
    disc(cx - r * 0.5, cy - r * 0.24, r * 0.13, (104, 170, 92))


# kitchen wall and floor
rect(0, 0, W, 700, (250, 232, 204))
rect(0, 700, W, H, (214, 170, 122))
for i in range(6):
    rect(0, 700 + i * 56, W, 704 + i * 56, (190, 146, 98))
# tile band
for x in range(0, W, 86):
    rect(x, 470, x + 80, 560, (172, 206, 196))
    rect(x, 470, x + 80, 478, (140, 182, 170))

# hanging lanterns
for cx in (150, 512, 874):
    line(cx, 0, cx, 74, 4, (90, 70, 52))
    ellipse(cx, 140, 62, 72, (216, 72, 56))
    ellipse(cx, 140, 44, 72, (232, 96, 72))
    ellipse(cx, 140, 22, 72, (244, 128, 92))
    rect(cx - 26, 62, cx + 26, 80, (90, 70, 52))
    rect(cx - 26, 200, cx + 26, 218, (90, 70, 52))
    line(cx, 218, cx, 252, 3, (216, 72, 56))

# noren curtain strips behind the chef
for i, x in enumerate(range(300, 760, 92)):
    rect(x, 250, x + 80, 430, (62, 96, 140) if i % 2 else (74, 112, 158))
    disc(x + 40, 340, 22, (250, 244, 228))

# --- octopus chef, centre ---
skin = (238, 116, 96)
skin_dark = (214, 92, 76)
skin_light = (250, 152, 128)
# arms first, behind the counter line (drawn before counter)
arms = [
    [(420, 560), (300, 600), (210, 560), (176, 486)],   # ladle arm
    [(440, 600), (330, 680), (250, 700), (206, 656)],   # stir arm
    [(470, 640), (420, 740), (350, 780), (300, 760)],   # chop arm
    [(560, 640), (620, 740), (700, 780), (748, 752)],   # bell arm
    [(590, 600), (700, 680), (786, 700), (828, 650)],   # egg arm
    [(606, 556), (720, 596), (820, 556), (856, 478)],   # noodle arm
    [(452, 520), (360, 470), (300, 420), (318, 356)],   # wave arm
    [(578, 520), (668, 462), (724, 414), (706, 350)],   # towel arm
]
for pts in arms:
    curve(pts, 30, skin_dark)
    curve(pts, 24, skin)
    ex, ey = pts[-1]
    disc(ex, ey, 26, skin)
    for a in range(0, 360, 72):
        disc(ex + 16 * math.cos(math.radians(a)),
             ey + 16 * math.sin(math.radians(a)), 7, skin_light)
# head
ellipse(512, 470, 150, 168, skin_dark)
ellipse(512, 458, 144, 162, skin)
ellipse(470, 396, 74, 62, skin_light)
# chef headband with knot
rect(366, 372, 658, 424, (250, 248, 242))
rect(366, 372, 658, 386, (216, 72, 56))
disc(512, 398, 17, (216, 72, 56))
curve([(652, 392), (716, 372), (748, 396)], 12, (250, 248, 242))
curve([(652, 410), (712, 424), (736, 452)], 12, (250, 248, 242))
# focused face: brows down, eyes on the pots, small mouth
line(424, 468, 478, 484, 9, (120, 52, 44))
line(600, 468, 546, 484, 9, (120, 52, 44))
disc(452, 508, 17, (44, 36, 40))
disc(572, 508, 17, (44, 36, 40))
disc(458, 502, 6, (255, 255, 255))
disc(578, 502, 6, (255, 255, 255))
ellipse(512, 566, 28, 13, (150, 62, 54))
ellipse(512, 562, 18, 7, (196, 102, 92))
disc(408, 548, 20, (248, 150, 130))
disc(616, 548, 20, (248, 150, 130))
# apron
rect(432, 612, 592, 716, (250, 248, 242))
rect(432, 612, 592, 640, (216, 72, 56))
disc(512, 676, 24, (216, 72, 56))

# counter
rect(40, 716, 984, 760, (146, 96, 58))
rect(40, 716, 984, 732, (176, 122, 74))
rect(60, 760, 964, H, (120, 78, 48))
for x in range(120, 960, 140):
    rect(x, 790, x + 8, 980, (100, 64, 40))

# big broth pot left, ladle in the arm's grip
ellipse(196, 716, 118, 34, (70, 76, 88))
rect(84, 640, 308, 716, (96, 104, 120))
ellipse(196, 640, 112, 32, (120, 130, 148))
ellipse(196, 638, 96, 26, (246, 196, 110))
for (x, y) in [(150, 634), (196, 646), (242, 634)]:
    disc(x, y, 10, (250, 222, 150))
line(176, 486, 196, 620, 8, (150, 156, 170))
disc(198, 628, 22, (170, 178, 192))

# noodle lift right: chopsticks raising a noodle curtain
line(856, 478, 806, 620, 7, (120, 80, 48))
line(872, 492, 830, 620, 7, (120, 80, 48))
for i in range(9):
    x = 792 + i * 10
    curve([(x, 618), (x - 8, 560), (x + 4, 512)], 5, (250, 222, 150))
bowl(828, 700, 92, (62, 96, 140), (250, 248, 242))

# finished bowls on the counter + egg cracking mid-air
bowl(430, 742, 74, (216, 72, 56), (250, 248, 242))
bowl(612, 742, 74, (62, 140, 110), (250, 248, 242))
disc(828, 636, 16, (255, 250, 240))
curve([(828, 652), (828, 680)], 6, (248, 196, 110))
# service bell
ellipse(748, 752, 34, 20, (232, 190, 92))
disc(748, 728, 9, (200, 158, 64))

# steam curls over pot and bowls
for (x, y) in [(150, 560), (216, 540), (430, 660), (612, 660), (828, 600)]:
    curve([(x, y), (x - 18, y - 44), (x + 14, y - 84), (x - 8, y - 124)],
          7, (255, 252, 246))

# stools in front
for cx in (240, 512, 784):
    ellipse(cx, 952, 92, 30, (216, 72, 56))
    ellipse(cx, 942, 92, 30, (232, 96, 72))
    rect(cx - 10, 962, cx + 10, 1010, (90, 64, 44))

raw = b''.join(b'\x00' + bytes(px[y * W * 3:(y + 1) * W * 3])
               for y in range(H))


def chunk(tag, data):
    c = struct.pack('>I', len(data)) + tag + data
    return c + struct.pack('>I', zlib.crc32(tag + data) & 0xffffffff)


png = (b'\x89PNG\r\n\x1a\n'
       + chunk(b'IHDR', struct.pack('>IIBBBBB', W, H, 8, 2, 0, 0, 0))
       + chunk(b'IDAT', zlib.compress(raw, 9))
       + chunk(b'IEND', b''))
out = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, 'entry.png'), 'wb') as f:
    f.write(png)
print(f'wrote entry.png {len(png)} bytes')
