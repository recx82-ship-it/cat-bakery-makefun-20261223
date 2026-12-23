"""A Cat Secretly Running a Christmas Bakery.

Pillow-only 1024x1024 scene. Midnight: the shop sign says CLOSED, the
snowy window is dark, but inside the ovens glow and a small cat in a
chef hat and flour-dusted apron stands on a stool, piping icing onto a
gingerbread house like she owns the place. Flour paw-prints, a ticket
rail of orders and a "NO HUMANS" note sell the secret.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
img = Image.new("RGB", (W, H), (52, 34, 40))
d = ImageDraw.Draw(img, "RGBA")
FD = "/usr/share/fonts/truetype/dejavu"


def font(size, bold=True):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    try:
        return ImageFont.truetype(os.path.join(FD, name), size)
    except OSError:
        return ImageFont.load_default(size=size)


def text(x, y, s, size, fill, anchor="mm"):
    d.text((x, y), s, font=font(size), fill=fill, anchor=anchor)


def ell(box, fill, outline=None, width=1):
    d.ellipse(box, fill=fill, outline=outline, width=width)


def rr(box, rad, fill, outline=None, width=1):
    d.rounded_rectangle(box, rad, fill=fill, outline=outline, width=width)


# --- Bakery interior: cream tiles, warm wood floor -------------------
d.rectangle([0, 0, W, 720], fill=(246, 228, 196))
for y in range(0, 720, 72):
    d.line([0, y, W, y], fill=(232, 208, 170), width=3)
for x in range(0, W, 96):
    d.line([x, 0, x, 720], fill=(236, 214, 178), width=3)
d.rectangle([0, 720, W, H], fill=(128, 82, 50))
for i in range(6):
    y = 736 + i * 50
    d.line([0, y, W, y], fill=(104, 64, 38), width=4)
d.rectangle([0, 0, W, 104], fill=(122, 44, 48))
text(512, 54, "THE MIDNIGHT CRUMB  ·  EST. 3 A.M.", 40, (255, 226, 170))

# Snowy window left with CLOSED sign (the humans think it's shut)
rr([44, 140, 318, 470], 14, (26, 40, 84), (146, 96, 58), 12)
d.line([181, 140, 181, 470], fill=(146, 96, 58), width=10)
d.line([44, 305, 318, 305], fill=(146, 96, 58), width=10)
ell([238, 162, 300, 224], (246, 240, 205))
for sx, sy, r in [(84, 190, 6), (128, 250, 5), (92, 392, 6), (258, 410, 5),
                  (150, 428, 4), (276, 282, 4)]:
    ell([sx - r, sy - r, sx + r, sy + r], (240, 246, 255))
d.polygon([(44, 470), (140, 416), (240, 452), (318, 424), (318, 470)],
          fill=(234, 242, 252))
rr([96, 330, 268, 402], 10, (250, 246, 234), (120, 84, 52), 5)
text(182, 356, "CLOSED", 40, (178, 40, 48))
text(182, 388, "(definitely)", 20, (140, 110, 84))
d.line([120, 330, 150, 306], fill=(90, 64, 40), width=4)
d.line([244, 330, 214, 306], fill=(90, 64, 40), width=4)

# String lights + garland under the sign band
cols = [(255, 92, 84), (255, 196, 64), (92, 220, 140), (96, 170, 255)]
pts = [(int(x), int(122 + 26 * math.sin(x / 170.0))) for x in range(0, 1025, 34)]
d.line(pts, fill=(52, 88, 56), width=7)
for i, (x, y) in enumerate(pts[1:-1]):
    c = cols[i % len(cols)]
    ell([x - 15, y - 4, x + 15, y + 26], c + (70,))
    ell([x - 9, y + 2, x + 9, y + 20], c)

# --- Shelves of bakes, right -----------------------------------------
for shelf_y in (252, 392, 532):
    d.rectangle([700, shelf_y + 92, 992, shelf_y + 112], fill=(146, 96, 58))
# top shelf: mince pies + stollen
for i in range(4):
    x = 722 + i * 68
    ell([x, 306, x + 56, 344], (216, 160, 92), (170, 116, 60), 4)
    d.line([x + 8, 325, x + 48, 325], fill=(150, 96, 48), width=5)
    d.line([x + 28, 310, x + 28, 340], fill=(150, 96, 48), width=5)
# middle shelf: gingerbread people in a row
for i in range(4):
    x = 738 + i * 66
    ell([x - 17, 404, x + 17, 438], (176, 110, 58))
    rr([x - 15, 436, x + 15, 492], 12, (176, 110, 58))
    d.line([x - 15, 452, x - 34, 472], fill=(176, 110, 58), width=13)
    d.line([x + 15, 452, x + 34, 472], fill=(176, 110, 58), width=13)
    ell([x - 5, 446, x + 5, 456], (206, 48, 52))
    ell([x - 5, 464, x + 5, 474], (92, 220, 140))
    ell([x - 9, 416, x - 3, 422], (60, 36, 24))
    ell([x + 3, 416, x + 9, 422], (60, 36, 24))
# bottom shelf: jars of flour, sugar, sprinkles
for i, (lab, col) in enumerate([("FLOUR", (250, 248, 240)),
                                ("SUGAR", (252, 236, 240)),
                                ("SPRINKLES", (255, 150, 180))]):
    x = 796 + i * 66
    rr([x, 552, x + 58, 644], 10, col, (150, 140, 130), 4)
    d.rectangle([x - 3, 536, x + 61, 556], fill=(178, 40, 48))
    text(x + 29, 600, lab, 11 if len(lab) > 6 else 15, (110, 84, 60))

# --- Oven, left-centre, glowing, tray of buns inside ------------------
rr([56, 520, 372, 872], 18, (88, 92, 104), (56, 60, 72), 6)
rr([88, 566, 340, 780], 14, (255, 150, 54))
rr([88, 566, 340, 780], 14, None, (40, 40, 48), 8)
for i in range(4):  # buns rising behind the glass
    x = 116 + i * 56
    ell([x, 668, x + 50, 716], (232, 168, 92), (190, 124, 60), 4)
    ell([x + 12, 652, x + 38, 680], (244, 192, 116))
d.rectangle([88, 716, 340, 732], fill=(70, 52, 40))
for i in range(4):  # knobs + timer
    ell([104 + i * 62, 524, 140 + i * 62, 560], (52, 56, 68))
    d.line([122 + i * 62, 542, 122 + i * 62, 528], fill=(240, 240, 240), width=5)
rr([88, 796, 340, 852], 10, (66, 70, 84))
text(214, 824, "BAKE  ·  04:12 LEFT", 26, (255, 214, 120))
# Heat shimmer + a mitten hanging off the handle
for x in (140, 214, 288):
    d.arc([x - 22, 470, x + 22, 540], 300, 60, fill=(255, 170, 90), width=6)
rr([330, 596, 392, 700], 26, (206, 48, 52))
ell([366, 640, 404, 690], (206, 48, 52))

# --- Counter with the gingerbread house being iced --------------------
d.rectangle([392, 700, 992, 740], fill=(170, 116, 72))
d.rectangle([412, 740, 972, 940], fill=(146, 96, 58))
for x in (452, 612, 772):
    rr([x, 770, x + 130, 906], 10, None, (116, 72, 42), 6)
# Glass display front with cakes
rr([432, 786, 932, 896], 8, (210, 232, 244, 90))
for i, col in enumerate([(255, 150, 180), (150, 90, 54), (250, 244, 228)]):
    x = 486 + i * 170
    rr([x, 828, x + 104, 884], 8, col)
    rr([x + 12, 800, x + 92, 832], 8, col)
    ell([x + 42, 782, x + 62, 802], (206, 48, 52))
# Gingerbread house on the counter
hx, hy = 640, 700
d.rectangle([hx - 110, hy - 150, hx + 110, hy], fill=(176, 110, 58),
            outline=(132, 78, 40), width=5)
d.polygon([(hx - 138, hy - 150), (hx, hy - 262), (hx + 138, hy - 150)],
          fill=(150, 88, 46), outline=(116, 64, 34))
for i in range(7):  # icing scallops on the roof edge
    x = hx - 126 + i * 42
    ell([x, hy - 168, x + 36, hy - 136], (252, 250, 244))
rr([hx - 34, hy - 96, hx + 34, hy], 16, (122, 72, 40))
ell([hx + 14, hy - 56, hx + 28, hy - 42], (240, 196, 64))
for wx in (hx - 84, hx + 52):  # lit windows
    rr([wx, hy - 126, wx + 34, hy - 84], 6, (255, 214, 110), (252, 250, 244), 4)
for i, c in enumerate(cols * 2):  # gumdrops along the base
    x = hx - 104 + i * 28
    ell([x, hy - 22, x + 22, hy], c)
# Piping bag trail of icing from the cat's paw to the roof
d.line([(520, 520), (560, 470), (612, 452)], fill=(252, 250, 244), width=9)

# --- The cat: on a stool, in charge -----------------------------------
# Stool
d.rectangle([428, 806, 576, 842], fill=(122, 72, 40))
for x in (446, 540):
    d.rectangle([x, 842, x + 22, 972], fill=(100, 58, 32))
# Tail curling round the stool leg, tip flicking
d.arc([380, 700, 560, 920], 90, 300, fill=(96, 96, 110), width=34)
ell([392, 742, 440, 790], (240, 238, 232))
# Body in a flour-dusted apron
ell([410, 520, 600, 830], (110, 110, 126))           # grey tabby body
for i in range(4):                                    # tabby stripes
    d.arc([430 + i * 6, 540 + i * 34, 590 - i * 6, 640 + i * 34],
          200, 340, fill=(84, 84, 100), width=9)
d.polygon([(448, 600), (562, 600), (592, 824), (418, 824)], fill=(250, 247, 238))
d.line([448, 600, 470, 540], fill=(250, 247, 238), width=16)
d.line([562, 600, 540, 540], fill=(250, 247, 238), width=16)
rr([462, 716, 548, 792], 10, None, (206, 190, 166), 5)  # apron pocket
for px, py in [(486, 660), (526, 700), (472, 748), (540, 640)]:
    ell([px - 16, py - 10, px + 16, py + 10], (255, 255, 255, 190))
# Back paws on the stool
ell([424, 786, 500, 830], (96, 96, 110))
ell([514, 786, 590, 830], (96, 96, 110))
# One paw piping icing, the other holding a spoon like a sceptre
d.line([560, 620, 522, 522], fill=(110, 110, 126), width=46)
d.polygon([(492, 470), (556, 470), (524, 548)], fill=(252, 250, 244),
          outline=(200, 190, 176))
ell([500, 496, 548, 544], (96, 96, 110))
d.line([452, 620, 392, 540], fill=(110, 110, 126), width=46)
d.line([392, 540, 356, 446], fill=(170, 150, 120), width=13)
ell([330, 396, 384, 456], (206, 196, 186), (160, 148, 136), 4)
ell([376, 516, 424, 564], (96, 96, 110))
# Head: ears, chef hat, caught-but-pleased face
d.polygon([(436, 420), (452, 322), (516, 386)], fill=(110, 110, 126))
d.polygon([(574, 420), (558, 322), (494, 386)], fill=(110, 110, 126))
d.polygon([(452, 402), (460, 348), (496, 386)], fill=(244, 178, 190))
d.polygon([(558, 402), (550, 348), (514, 386)], fill=(244, 178, 190))
ell([420, 360, 592, 560], (124, 124, 140))
ell([462, 452, 550, 540], (240, 238, 232))            # muzzle
d.polygon([(494, 470), (518, 470), (506, 486)], fill=(226, 110, 140))
d.arc([470, 478, 506, 512], 20, 130, fill=(70, 62, 72), width=6)
d.arc([506, 478, 542, 512], 50, 160, fill=(70, 62, 72), width=6)
for ex in (468, 544):                                 # wide caught eyes
    ell([ex - 27, 414, ex + 27, 472], (252, 250, 244), (70, 62, 72), 4)
    ell([ex - 12, 428, ex + 12, 464], (40, 34, 40))
    ell([ex - 7, 432, ex + 3, 442], (255, 255, 255))
d.line([438, 402, 486, 390], fill=(84, 84, 100), width=9)   # brows up
d.line([526, 390, 574, 402], fill=(84, 84, 100), width=9)
for sx, sy, ex, ey in [(452, 486, 384, 474), (452, 502, 390, 508),
                       (560, 486, 628, 474), (560, 502, 622, 508)]:
    d.line([sx, sy, ex, ey], fill=(240, 238, 232), width=4)
# Chef hat, slightly too big, holly on the band
ell([430, 252, 582, 372], (252, 250, 244))
ell([404, 292, 508, 380], (252, 250, 244))
ell([504, 292, 608, 380], (252, 250, 244))
rr([428, 340, 584, 396], 14, (240, 236, 226), (206, 198, 184), 4)
for dx, dy in [(-14, 0), (14, 0), (0, -12)]:
    ell([506 + dx - 10, 368 + dy - 10, 506 + dx + 10, 368 + dy + 10],
        (206, 48, 52))
ell([472, 352, 500, 380], (34, 96, 52))
ell([512, 352, 540, 380], (34, 96, 52))
# Flour on one cheek
ell([428, 452, 478, 496], (255, 255, 255, 170))

d.line([566, 636, 618, 540], fill=(110, 110, 126), width=44)
d.polygon([(592, 486), (656, 486), (624, 562)], fill=(252, 250, 244),
          outline=(200, 190, 176))
ell([596, 516, 644, 562], (96, 96, 110))
d.line([624, 556, 640, 486], fill=(252, 250, 244), width=8)
# Order tickets on a rail + the secret note
d.line([356, 208, 692, 208], fill=(120, 84, 52), width=7)
for i, t in enumerate(["12 MINCE", "1 HOUSE", "NO HUMANS"]):
    x = 356 + i * 112
    rr([x, 212, x + 104, 288], 6, (252, 250, 240), (190, 176, 152), 3)
    text(x + 52, 238, t.split()[0], 24, (90, 66, 44))
    text(x + 52, 266, t.split()[1], 21, (178, 40, 48) if i == 2 else (90, 66, 44))

# Flour paw-prints across the floor to the stool
def paw(cx, cy, s):
    ell([cx - s, cy - s * 0.7, cx + s, cy + s * 0.7], (252, 250, 244, 210))
    for dx, dy in [(-s, -s), (-s * 0.35, -s * 1.25), (s * 0.35, -s * 1.25),
                   (s, -s)]:
        ell([cx + dx - s * 0.42, cy + dy - s * 0.42,
             cx + dx + s * 0.42, cy + dy + s * 0.42], (252, 250, 244, 210))


for cx, cy, s in [(180, 946, 19), (300, 972, 21), (640, 962, 20),
                  (772, 936, 18), (884, 968, 19)]:
    paw(cx, cy, s)
# Sack of flour tipped by the counter
d.polygon([(862, 940), (978, 940), (958, 846), (882, 846)], fill=(226, 210, 182),
           outline=(180, 160, 128))
text(920, 898, "FLOUR", 22, (140, 112, 76))
ell([852, 946, 962, 986], (252, 250, 244))

# Speech bubble
rr([338, 108, 682, 186], 34, (252, 250, 244), (90, 66, 52), 5)
d.polygon([(486, 180), (506, 252), (540, 182)], fill=(252, 250, 244))
text(510, 148, "You saw nothing.", 34, (70, 48, 44))

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
img.save(os.path.join(out_dir, "entry.png"))
print("wrote", os.path.join(out_dir, "entry.png"), img.size)
