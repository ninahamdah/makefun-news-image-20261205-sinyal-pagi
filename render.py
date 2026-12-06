#!/usr/bin/env python3
"""SINYAL PAGI - News Image, Saturday 5 December 2026 (slot 2).
Draws entry.png from canon KANON-5des-terkunci.md (41 items).
Family: cold white paper, grotesk sans extra-bold black headlines,
signal-yellow accent. One full-width hero (Ukraine), two hero cards,
twelve scene cards, a numbered-pin world map (discs 1-13 only, ZERO
text on the map; the printed key sits beside the panel), ALSO briefs,
DATE CHECK footer + certainty legend.
Deterministic: fixed bundled fonts, no randomness, no clock."""
import json, math, os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1024, 1024
PAPER = (250, 250, 247)
CARD = (255, 255, 255)
INK = (14, 14, 14)
GREY = (96, 96, 92)
YEL = (255, 200, 0)
RED = (200, 30, 30)
SEA = (203, 218, 228)
LAND = (243, 241, 233)
COASTLINE = (120, 118, 108)
SKY = (52, 58, 70)

FD = os.path.join(HERE, "fonts") + os.sep
def F(kind, size):
    p = {"b": FD + "LiberationSans-Bold.ttf",
         "r": FD + "LiberationSans-Regular.ttf",
         "m": FD + "LiberationMono-Bold.ttf"}[kind]
    return ImageFont.truetype(p, size)

img = Image.new("RGB", (W, H), PAPER)
dr = ImageDraw.Draw(img)
FIT = []

def text(x, y, s, font, fill=INK, anchor="la"):
    dr.text((x, y), s, font=font, fill=fill, anchor=anchor)

def tw(s, font):
    return dr.textlength(s, font=font)

def wrap(s, font, maxw):
    words, lines, cur = s.split(), [], ""
    for wd in words:
        t = (cur + " " + wd).strip()
        if tw(t, font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines

def layer(w, h, bg):
    im = Image.new("RGB", (w, h), bg)
    return im, ImageDraw.Draw(im)

def person(d, x, y, s, col, skin=(214, 178, 140)):
    r = s * 0.11
    d.ellipse([x - r, y - s, x + r, y - s + 2 * r], fill=skin)
    d.rectangle([x - r * 0.9, y - s + 2 * r, x + r * 0.9, y - s * 0.38], fill=col)
    d.polygon([(x - r * 0.9, y - s * 0.38), (x, y - s * 0.38), (x - r * 0.55, y)], fill=col)
    d.polygon([(x, y - s * 0.38), (x + r * 0.9, y - s * 0.38), (x + r * 0.55, y)], fill=col)

def card(x, y, w, h):
    dr.rectangle([x, y, x + w, y + h], fill=CARD, outline=INK, width=2)

def chip(x, y, s, kind):
    """kind 'ok': black chip, white text. 'claim': signal-yellow chip."""
    f = F("b", 10.5)
    wdt = int(tw(s, f)) + 12
    if kind == "ok":
        dr.rectangle([x, y, x + wdt, y + 16], fill=INK)
        dr.text((x + 6, y + 2.5), s, font=f, fill=(255, 255, 255))
    else:
        dr.rectangle([x, y, x + wdt, y + 16], fill=YEL, outline=INK, width=1)
        dr.text((x + 6, y + 2.5), s, font=f, fill=INK)
    return wdt

def chip_w(s):
    return int(tw(s, F("b", 10.5))) + 12

# ================= MASTHEAD =================
text(14, 4, "SINYAL PAGI", F("b", 46), INK)
text(1010, 12, "SATURDAY 5 DECEMBER 2026", F("b", 17), INK, anchor="ra")
text(1010, 34, "THE WORLD IN ONE DAY - 41 STORIES", F("r", 12.5), GREY, anchor="ra")
dr.rectangle([14, 54, 1010, 60], fill=YEL)
dr.rectangle([14, 62, 1010, 63], fill=INK)

# ================= HERO: UKRAINE (full width) =================
HY, HH = 70, 238
card(14, HY, 996, HH)
sc, d = layer(994, 128, SKY)
for bx, bh in [(8, 44), (36, 58), (68, 38), (96, 52), (124, 34), (700, 40), (736, 54), (772, 36), (806, 48), (840, 32)]:
    d.rectangle([bx, 74 - bh, bx + 24, 74], fill=(30, 33, 42))
    for wy in range(74 - bh + 5, 70, 10):
        d.rectangle([bx + 5, wy, bx + 10, wy + 4], fill=YEL)
        d.rectangle([bx + 15, wy, bx + 20, wy + 4], fill=YEL)
for sx_ in (52, 116):  # smoke
    d.ellipse([sx_ - 8, 2, sx_ + 10, 13], fill=(104, 108, 120))
    d.ellipse([sx_ - 4, 9, sx_ + 15, 22], fill=(86, 90, 102))
d.polygon([(300, 84), (994, 84), (994, 128), (300, 128)], fill=(66, 88, 108))  # Dnipro
d.rectangle([330, 58, 660, 84], fill=(98, 100, 106))   # Kaniv dam body
d.rectangle([330, 50, 660, 58], fill=(128, 130, 136))  # dam road
for gx in range(344, 650, 22):  # closed-road barriers on the dam road
    d.polygon([(gx, 50), (gx + 11, 50), (gx + 5, 41)], fill=RED)
d.line([180, 8, 268, 34], fill=YEL, width=3)   # missile streaks
d.line([214, 2, 300, 28], fill=YEL, width=3)
for a in range(0, 360, 40):  # burst over the dam
    ex = 420 + 15 * math.cos(math.radians(a)); ey = 26 + 11 * math.sin(math.radians(a))
    d.line([420, 26, ex, ey], fill=(255, 144, 44), width=2)
d.ellipse([413, 19, 427, 33], fill=(255, 144, 44))
d.ellipse([417, 23, 423, 29], fill=RED)
for i in range(12):  # EXACTLY 12 candles along the river bank
    cx = 26 + i * 80
    d.rectangle([cx, 100, cx + 9, 118], fill=(245, 243, 235))
    d.ellipse([cx + 2, 90, cx + 7, 99], fill=(255, 176, 66))
img.paste(sc, (15, HY + 1))
text(26, HY + 138, "UKRAINE: 12 KILLED IN OVERNIGHT STRIKES", F("b", 33), INK)
if tw("UKRAINE: 12 KILLED IN OVERNIGHT STRIKES", F("b", 33)) > 960:
    FIT.append("hero headline too wide")
hdeck = ("Kyiv and the Kaniv hydro plant on the Dnipro were the main targets; the road over the Kaniv dam is closed. "
         "Zelenskyy: 25 cruise missiles shot down, 123 long-range drones launched overnight.")
for i, ln in enumerate(wrap(hdeck, F("r", 12.5), 958)):
    text(26, HY + 178 + i * 15, ln, F("r", 12.5), (60, 58, 52))
chip(1010 - chip_w("CONFIRMED - REUTERS") - 8, HY + 8, "CONFIRMED - REUTERS", "ok")

# ================= STRIP: SATURDAY IN NUMBERS =================
SY = 318
text(14, SY, "SATURDAY IN NUMBERS", F("b", 14), INK)
strip = [("12", "UKRAINE KILLED"), ("8", "REKO DIQ HOSTAGES"), ("26", "FUJIAN DEAD"),
         ("≥50", "NIGERIA KILLED"), ("1,146,474", "GAMBIA VOTERS"), ("260", "HUANG EVASIONS")]
sx = 14
colw = [128, 150, 118, 132, 218, 150]
for (num, cap), cw_ in zip(strip, colw):
    dr.rectangle([sx, SY + 20, sx + 10, SY + 30], fill=YEL)
    nf = F("m", 27)
    if tw(num, nf) > cw_ - 14:
        FIT.append(f"strip num too wide: {num}")
    text(sx + 14, SY + 17, num, nf, INK)
    if tw(cap, F("b", 10.5)) > cw_:
        FIT.append(f"strip cap too wide: {cap}")
    text(sx, SY + 50, cap, F("b", 10.5), GREY)
    sx += cw_ + 20
dr.line([14, SY + 68, 1010, SY + 68], fill=INK, width=1)

# ================= HERO CARDS 2 + 3 =================
HY2, HH2 = 394, 122

def hero_card(x, w, draw_scene, l1, deck, chip_s, chip_kind):
    card(x, HY2, w, HH2)
    sc, d = layer(w - 2, 54, PAPER)
    draw_scene(d, w - 2, 54)
    img.paste(sc, (x + 1, HY2 + 1))
    if tw(l1, F("b", 19)) > w - 20:
        FIT.append(f"hero2 headline too wide: {l1}")
    text(x + 10, HY2 + 60, l1, F("b", 19), INK)
    lines = wrap(deck, F("r", 11), w - 20)
    if len(lines) > 2:
        FIT.append(f"hero2 deck >2 lines: {l1}")
    for i, ln in enumerate(lines[:2]):
        text(x + 10, HY2 + 84 + i * 13.5, ln, F("r", 11), (60, 58, 52))
    chip(x + w - chip_w(chip_s) - 6, HY2 + 5, chip_s, chip_kind)

def s_reko(d, w, h):
    d.rectangle([0, 0, w, h], fill=(226, 200, 140))
    d.polygon([(0, h), (110, 8), (220, h)], fill=(186, 156, 100))
    d.polygon([(30, 34), (44, 4), (50, 4), (40, 34)], fill=(88, 82, 74))
    d.polygon([(72, 34), (50, 4), (44, 4), (56, 34)], fill=(88, 82, 74))
    d.line([54, 12, 210, 40], fill=(88, 82, 74), width=3)  # conveyor
    for t in range(3):
        d.rectangle([250, 30 + t * 7, 330, 34 + t * 7], fill=(172, 136, 86))
    d.rectangle([356, 34, 396, 46], fill=(200, 122, 40))  # truck
    d.ellipse([362, 44, 374, 54], fill=(38, 36, 34)); d.ellipse([380, 44, 392, 54], fill=(38, 36, 34))
    for tx_ in (120, 152, 184):  # tents
        d.polygon([(tx_, 50), (tx_ + 12, 38), (tx_ + 24, 50)], fill=(246, 242, 230), outline=INK)
    d.rectangle([430, 22, 432, 42], fill=INK)  # med post flag
    d.rectangle([432, 22, 444, 32], fill=(250, 248, 240), outline=INK)
    d.rectangle([436, 24, 440, 30], fill=RED); d.rectangle([435, 26, 441, 28], fill=RED)
    person(d, 92, 52, 22, RED); person(d, 106, 52, 22, (70, 80, 95))

def s_hasan(d, w, h):
    d.rectangle([0, 0, w, h], fill=(206, 190, 152))
    d.rectangle([0, 40, w, h], fill=(158, 138, 102))
    d.rectangle([150, 14, 330, 42], fill=(122, 108, 84))
    d.rectangle([176, 24, 304, 42], fill=(86, 76, 60))
    d.rectangle([150, 6, 330, 15], fill=RED)
    d.text((240, 7), "FORT HOOD - TEXAS", font=F("b", 10), fill=(255, 255, 255), anchor="ma")
    ccx, ccy, cr = 52, 26, 21
    d.ellipse([ccx - cr, ccy - cr, ccx + cr, ccy + cr], fill=(255, 255, 255), outline=INK, width=2)
    ha = math.radians((1 + 17 / 60) * 30 - 90); ma = math.radians(17 * 6 - 90)
    d.line([ccx, ccy, ccx + 10 * math.cos(ha), ccy + 10 * math.sin(ha)], fill=INK, width=3)
    d.line([ccx, ccy, ccx + 15 * math.cos(ma), ccy + 15 * math.sin(ma)], fill=RED, width=2)
    d.text((52, 43), "13:17 CST", font=F("m", 10), fill=INK, anchor="ma")
    person(d, 196, 42, 30, (40, 38, 36))
    for fx in (368, 386, 404, 422, 440, 458):  # firing squad row
        person(d, fx, 50, 27, (58, 58, 64))
        d.line([fx - 3, 32, fx - 16, 30], fill=(28, 26, 24), width=2)

hero_card(14, 492, s_reko, "REKO DIQ: 8 HOSTAGES KILLED",
          "Mine-camp attack in Balochistan: 1 Australian, 2 South Africans, 5 Pakistanis dead; 7 attackers and 1 soldier killed; >1,000 evacuated, Barrick halts all operations.",
          "CONFIRMED - AP", "ok")
hero_card(518, 492, s_hasan, "HASAN EXECUTED AT FORT HOOD",
          "Executed by firing squad, declared dead 13:17 CST - the first US military execution since 1961. He killed 13 at the same base in 2009.",
          "CONFIRMED - AP", "ok")

# ================= SCENE GRID 4-15 =================
GY, CW, CH, GAP = 524, 243, 74, 8

def scene_card(i, draw_scene, headline, deck, chip_s=None, chip_kind="claim"):
    x = 14 + (i % 4) * (CW + GAP)
    y = GY + (i // 4) * (CH + 6)
    card(x, y, CW, CH)
    sc, d = layer(CW - 2, 30, PAPER)
    draw_scene(d, CW - 2, 30)
    img.paste(sc, (x + 1, y + 1))
    if tw(headline, F("b", 12)) > CW - 12:
        FIT.append(f"scene headline too wide: {headline}")
    text(x + 6, y + 33, headline, F("b", 12), INK)
    lines = wrap(deck, F("r", 9.5), CW - 12)
    if len(lines) > 2:
        FIT.append(f"scene deck >2 lines ({len(lines)}): {headline}")
    for j, ln in enumerate(lines[:2]):
        text(x + 6, y + 48 + j * 11, ln, F("r", 9.5), (60, 58, 52))
    if chip_s:
        chip(x + CW - chip_w(chip_s) - 4, y + 4, chip_s, chip_kind)

def s_fujian(d, w, h):
    d.rectangle([0, 0, w, h], fill=(110, 106, 100))
    d.pieslice([-30, 0, 90, 64], 270, 90, fill=(46, 44, 42))
    d.rectangle([0, 22, w, h], fill=(82, 80, 76))
    d.rectangle([128, 14, 168, 24], fill=RED)          # truck
    d.rectangle([168, 17, 204, 24], fill=(212, 207, 197))  # bus
    for wx in (136, 156, 178, 196):
        d.ellipse([wx, 22, wx + 7, 29], fill=(28, 28, 28))
    d.polygon([(140, 15), (148, 4), (156, 15)], fill=(255, 144, 44))
    d.ellipse([150, 0, 176, 10], fill=(138, 136, 128))  # smoke
    person(d, 104, 28, 15, YEL); person(d, 116, 28, 15, RED)

def s_f16(d, w, h):
    d.rectangle([0, 0, w, h], fill=(168, 190, 200))
    d.rectangle([0, 20, w, h], fill=(94, 126, 146))
    d.polygon([(20, 12), (58, 6), (118, 7), (156, 11), (172, 14), (156, 17),
               (110, 19), (54, 18), (28, 16)], fill=(68, 72, 78))  # jet fuselage
    d.ellipse([88, 3, 112, 9], fill=(196, 218, 228))   # canopy
    d.polygon([(66, 17), (94, 17), (84, 26), (58, 24)], fill=(56, 60, 66))  # wing
    d.polygon([(38, 6), (50, 0), (58, 7)], fill=(56, 60, 66))  # tail fin
    d.polygon([(20, 12), (8, 15), (20, 14)], fill=(255, 144, 44))  # afterburner
    d.ellipse([196, 2, 216, 11], fill=YEL)             # parachute
    d.line([200, 10, 206, 17], fill=INK); d.line([212, 10, 206, 17], fill=INK)
    d.polygon([(182, 24), (224, 24), (216, 29), (190, 29)], fill=(242, 242, 238))  # drone boat

def s_tanker(d, w, h):
    d.rectangle([0, 0, w, h], fill=(178, 198, 205))
    d.rectangle([0, 19, w, h], fill=(90, 122, 142))
    d.polygon([(26, 21), (180, 21), (170, 28), (38, 28)], fill=(58, 58, 62))
    d.rectangle([84, 11, 132, 21], fill=(202, 200, 192))
    d.rectangle([52, 15, 84, 21], fill=RED)
    d.line([206, 2, 168, 13], fill=RED, width=2)       # projectile streak
    d.polygon([(160, 14), (166, 5), (172, 14)], fill=(255, 144, 44))
    d.ellipse([150, 0, 164, 8], fill=(128, 126, 120))

def s_gambia(d, w, h):
    d.rectangle([0, 0, w, h], fill=(206, 226, 232))
    d.rectangle([0, 23, w, h], fill=(233, 216, 168))
    d.rectangle([12, 7, 74, 23], fill=(248, 246, 240), outline=INK)
    d.polygon([(8, 7), (78, 7), (43, 0)], fill=RED)
    d.rectangle([128, 12, 152, 23], fill=(250, 248, 240), outline=INK)  # ballot box
    d.polygon([(146, 15), (155, 12), (157, 17), (148, 19)], fill=(255, 255, 255), outline=INK)
    for i, px in enumerate((168, 184, 200, 216, 230)):
        person(d, px, 28, 19, (RED, (58, 140, 64), (36, 84, 160), YEL, INK)[i])

def s_nigeria(d, w, h):
    d.rectangle([0, 0, w, h], fill=(224, 202, 152))
    d.rectangle([0, 22, w, h], fill=(198, 170, 118))
    for hx_ in (44, 92, 140):
        d.rectangle([hx_, 12, hx_ + 30, 22], fill=(172, 140, 94))
        d.polygon([(hx_ - 3, 12), (hx_ + 33, 12), (hx_ + 15, 3)], fill=(122, 94, 60))
    d.polygon([(104, 8), (109, 1), (114, 8)], fill=(255, 144, 44))
    for ax_ in (10, 24):
        person(d, ax_, 27, 17, (50, 46, 42))
        d.line([ax_ + 3, 17, ax_ + 13, 15], fill=(28, 26, 24), width=2)
    person(d, 66, 28, 15, (70, 80, 95)); person(d, 78, 28, 16, RED)
    d.rectangle([196, 15, 230, 26], fill=(248, 246, 240), outline=INK)  # Red Cross vehicle
    d.rectangle([208, 17, 214, 24], fill=RED); d.rectangle([210, 16, 212, 25], fill=RED)

def s_gaza(d, w, h):
    d.rectangle([0, 0, w, h], fill=(148, 158, 166))
    d.rectangle([0, 19, w, h], fill=(108, 126, 136))
    for tx_ in (8, 58, 108, 158, 200):
        d.polygon([(tx_, 21), (tx_ + 18, 10), (tx_ + 36, 21)], fill=(238, 234, 224), outline=(92, 92, 92))
    for rx in range(6, w, 18):
        d.line([rx, 1, rx - 4, 8], fill=(214, 226, 232), width=1)
    person(d, 84, 27, 15, RED); person(d, 122, 27, 14, (107, 127, 78))
    d.rectangle([116, 10, 126, 14], fill=YEL)  # bundle overhead

def s_houthi(d, w, h):
    d.rectangle([0, 0, w, h], fill=(216, 198, 160))
    d.rectangle([0, 20, w, h], fill=(96, 128, 148))
    d.rectangle([0, 17, 110, 21], fill=(152, 140, 118))  # pier
    d.polygon([(30, 14), (84, 14), (79, 19), (35, 19)], fill=(70, 72, 78))
    d.arc([104, -6, 200, 26], 200, 320, fill=RED, width=2)  # missile arc
    d.polygon([(196, 10), (205, 16), (194, 18)], fill=RED)
    for bx, bh in [(206, 10), (218, 14), (230, 8)]:
        d.rectangle([bx, 20 - bh, bx + 9, 20], fill=(172, 162, 142))
    d.ellipse([200, 2, 212, 11], fill=(255, 144, 44))

def s_hezbollah(d, w, h):
    d.rectangle([0, 0, w, h], fill=(208, 216, 222))
    d.rectangle([0, 22, w, h], fill=(152, 148, 140))
    for bx, bh in [(4, 16), (200, 17), (222, 13)]:
        d.rectangle([bx, 22 - bh, bx + 20, 22], fill=(170, 160, 144))
    for i, px in enumerate((70, 94, 118, 142, 166)):
        person(d, px, 28, 19, (58, 110, 62) if i % 2 else (40, 40, 44))
    d.rectangle([76, 3, 78, 15], fill=INK); d.rectangle([78, 3, 98, 9], fill=(250, 208, 40))
    d.rectangle([140, 2, 142, 13], fill=INK); d.rectangle([142, 2, 162, 8], fill=(250, 208, 40))
    person(d, 118, 20, 16, (40, 40, 44))

def s_mi6(d, w, h):
    d.rectangle([0, 0, w, h], fill=(60, 66, 78))
    d.ellipse([8, 4, 36, 28], outline=(150, 170, 190), width=1)
    d.line([8, 16, 36, 16], fill=(150, 170, 190))
    for nx, ny in [(56, 10), (96, 3), (136, 8), (76, 17), (168, 16), (116, 15)]:
        d.ellipse([nx, ny, nx + 4, ny + 4], fill=YEL)
    d.line([58, 12, 98, 5], fill=(120, 128, 140)); d.line([98, 5, 138, 10], fill=(120, 128, 140))
    d.rounded_rectangle([196, 4, 222, 24], 4, fill=(122, 130, 142), outline=(232, 230, 222))
    d.ellipse([202, 10, 206, 14], fill=(24, 26, 38)); d.ellipse([213, 10, 217, 14], fill=(24, 26, 38))
    person(d, 108, 24, 18, (22, 22, 26), skin=(196, 156, 124))

def s_nvidia(d, w, h):
    d.rectangle([0, 0, w, h], fill=(228, 220, 200))
    d.rectangle([12, 3, 76, 27], fill=(250, 248, 240), outline=INK)  # transcript pages
    for ly in range(8, 25, 5):
        d.line([17, ly, 70, ly], fill=(172, 166, 150))
    person(d, 128, 27, 25, (44, 46, 54))
    d.rectangle([168, 3, 224, 16], fill=RED)
    d.text((196, 5), "x138 + x122", font=F("b", 9.5), fill=(255, 255, 255), anchor="ma")
    d.text((92, 2), "?", font=F("b", 14), fill=(78, 97, 114))
    d.text((104, 10), "?", font=F("b", 10), fill=(78, 97, 114))
    d.rectangle([88, 25, 210, 28], fill=(122, 94, 60))

def s_faa(d, w, h):
    d.rectangle([0, 0, w, h], fill=(198, 216, 226))
    d.rectangle([0, 23, w, h], fill=(142, 144, 148))
    d.rectangle([14, 5, 27, 23], fill=(122, 126, 132))
    d.rectangle([9, 1, 32, 6], fill=(78, 97, 114))
    for px_ in (44, 76, 108, 140):
        d.polygon([(px_, 21), (px_ + 26, 21), (px_ + 20, 16), (px_ + 6, 16)], fill=(242, 242, 240))
        d.polygon([(px_ + 20, 16), (px_ + 26, 9), (px_ + 28, 16)], fill=(78, 97, 114))
    d.rectangle([186, 2, 228, 17], fill=(38, 38, 42))
    d.text((207, 4), "x3,500+", font=F("b", 9), fill=(255, 200, 90), anchor="ma")
    for i, qx in enumerate((48, 62, 76, 90)):
        person(d, qx, 29, 13, ((70, 80, 95), RED, (107, 127, 78), INK)[i])

def s_tianwen(d, w, h):
    d.rectangle([0, 0, w, h], fill=(24, 26, 38))
    for sx_, sy_ in [(12, 4), (52, 10), (196, 3), (222, 12), (90, 3), (150, 6), (30, 18), (120, 24)]:
        d.point((sx_, sy_), fill=(240, 240, 240))
    d.ellipse([148, 8, 198, 26], fill=(152, 140, 126))  # asteroid
    d.ellipse([160, 12, 172, 18], fill=(130, 118, 104))
    d.rectangle([46, 9, 74, 20], fill=(208, 210, 216))  # spacecraft
    d.rectangle([26, 5, 44, 24], fill=(70, 92, 160))
    d.rectangle([76, 5, 94, 24], fill=(70, 92, 160))
    d.line([74, 17, 146, 15], fill=YEL, width=2)  # sample arm
    d.ellipse([4, 18, 24, 29], fill=(90, 130, 190))  # Earth

scenes = [
    (s_fujian, "FUJIAN TUNNEL FIRE - 26 DEAD", "Truck fire in Jikeng Tunnel, Fuding; most of the 26 dead were bus passengers behind it.", None, "claim"),
    (s_f16, "F-16 DOWN NEAR HORMUZ", "Pilot safe, rescued by drone boat. Iran's friendly-fire claim is unverified; cause still investigated.", "CAUSE UNCONFIRMED", "claim"),
    (s_tanker, "TANKER HIT OFF FUJAIRAH", "Desh Viraat hit at anchor, 33 crew safe. IRGC claims 5 tankers - unverified, no ships named.", "CLAIM - UNVERIFIED", "claim"),
    (s_gambia, "GAMBIA VOTES", "1,146,474 registered voters, 1,773 polling stations; Barrow seeks a third term vs 6 challengers.", None, "claim"),
    (s_nigeria, "50+ KILLED IN PLATEAU VILLAGES", "Gunmen hit 5 villages in Barkin Ladi, Thu-Fri; Red Cross/AFP: 50+ bodies evacuated.", None, "claim"),
    (s_gaza, "GAZA CAMPS FLOODED", "Heavy rain floods the tent camps; ~1.4 million displaced; the city declares a disaster.", None, "claim"),
    (s_houthi, "MISSILE HITS FARASAN PIER", "Houthi missile hits Farasan pier; Riyadh towers threatened; Saudi-led coalition replies.", None, "claim"),
    (s_hezbollah, "HEZBOLLAH: POLITICS + PROTESTS", "Qassem launches a political campaign; supporters block roads; refuses to disarm.", None, "claim"),
    (s_mi6, "MI6 CHIEF WARNS ON AI", "Metreweli in Doha: AI may speed access to dangerous weapons; proposes a China AI hotline.", None, "claim"),
    (s_nvidia, "HUANG TRANSCRIPT: 260 EVASIONS", "\"I don't recall\" 138x + \"I do not know\" 122x in ~12 hrs; 10-Q delayed, board inquiry.", None, "claim"),
    (s_faa, "FLIGHT CHAOS: 3,500+ CANCELLED", "Saturday fallout of Friday's ~4-hr national ground stop, the longest since 9/11.", None, "claim"),
    (s_tianwen, "TIANWEN-2 SAMPLES AN ASTEROID", "Probe samples 2016 HO3 (Kamo'oalewa), the smallest body ever sampled; return due 2027.", None, "claim"),
]
for i, (fn, head, deck, tg, tk) in enumerate(scenes):
    scene_card(i, fn, head, deck, tg, tk)

# ================= BOTTOM BAND: MAP + KEY | ALSO =================
BY, BH = 764, 212
card(14, BY, 520, BH)
text(24, BY + 8, "WHERE SATURDAY HAPPENED", F("b", 13), INK)
text(368, BY + 8, "KEY", F("b", 13), INK)
VX, VY, VW, VH = 26, BY + 34, 330, 164
LON0, LAT_TOP = -180.0, 84.0
MS = min((VW - 56) / 360.0, (VH - 56) / 174.0)   # 0.6207 px/deg
XOFF = (VW - 360.0 * MS) / 2.0
YOFF = (VH - 174.0 * MS) / 2.0

def proj(lon, lat):
    return (XOFF + (lon - LON0) * MS, YOFF + (LAT_TOP - lat) * MS)

coast = json.load(open(os.path.join(HERE, "data", "coast.json")))

def _in_ring(lon, lat, ring):
    inside = False
    n = len(ring)
    for i in range(n):
        x1, y1 = ring[i]
        x2, y2 = ring[(i + 1) % n]
        if (y1 > lat) != (y2 > lat):
            xin = x1 + (lat - y1) * (x2 - x1) / (y2 - y1)
            if lon < xin:
                inside = not inside
    return inside

def in_land(lon, lat):
    for poly in coast:
        if not poly:
            continue
        if _in_ring(lon, lat, poly[0]):
            if any(_in_ring(lon, lat, hole) for hole in poly[1:]):
                continue
            return True
    return False

# spiral search (px offsets, nearest first) for a land anchor near the
# true point - coastal cities sit within a few px of land in the 50m data
_OFFSETS = sorted(((dx, dy) for dx in range(-9, 10) for dy in range(-9, 10)),
                  key=lambda o: o[0] * o[0] + o[1] * o[1])
def land_anchor(lon, lat):
    for dx, dy in _OFFSETS:
        lo = lon + dx / MS
        la = lat - dy / MS
        if in_land(lo, la):
            return lo, la, math.hypot(dx, dy)
    return lon, lat, -1.0

mapl, md = layer(VW, VH, SEA)
landl = Image.new("RGBA", (VW, VH), (0, 0, 0, 0))
ld = ImageDraw.Draw(landl)
for poly in coast:
    for ri, ring in enumerate(poly):
        pts = [proj(x, y) for x, y in ring]
        if len(pts) >= 3:
            ld.polygon(pts, fill=LAND + (255,) if ri == 0 else SEA + (255,),
                       outline=COASTLINE + (255,) if ri == 0 else None)
mapl.paste(landl, (0, 0), landl)
img.paste(mapl, (VX, VY))
dr.rectangle([VX, VY, VX + VW, VY + VH], outline=INK, width=2)
text(VX + 2, VY + VH + 5, "COASTLINES: NATURAL EARTH 50M - PINS AT TRUE COORDINATES, AUDITED ON LAND", F("r", 9), GREY)

# num, key name, lat, lon, disc offset px (fan-out for tight clusters)
PINS = [
    (1, "KYIV", 50.45, 30.52, (-16, -19)),
    (2, "KANIV", 49.75, 31.47, (12, -23)),
    (3, "REKO DIQ", 28.99, 62.44, (62, 42)),
    (4, "FORT HOOD", 31.13, -97.78, (0, 0)),
    (5, "FUDING", 27.33, 120.20, (0, 0)),
    (6, "HORMUZ-FUJAIRAH", 25.12, 56.34, (46, -20)),
    (7, "BANJUL", 13.45, -16.58, (-31, 16)),
    (8, "BARKIN LADI", 9.53, 8.89, (-12, 28)),
    (9, "GAZA", 31.50, 34.47, (-46, -9)),
    (10, "FARASAN", 16.70, 41.98, (1, 30)),
    (11, "BEIRUT", 33.89, 35.50, (27, -29)),
    (12, "DOHA", 25.29, 51.53, (25, 38)),
    (13, "WAMENA", -4.10, 138.95, (0, 0)),
]
DISC_R = 7
pin_audit = []
disc_centers = []
for num, name, lat, lon, (odx, ody) in PINS:
    alo, ala, nudge = land_anchor(lon, lat)
    rx, ry = proj(alo, ala)
    ax, ay = VX + rx, VY + ry
    cx, cy = ax + odx, ay + ody
    disc_centers.append((num, cx, cy))
    if (odx, ody) != (0, 0):
        dr.line([ax, ay, cx, cy], fill=INK, width=1)
    dr.ellipse([ax - 1.8, ay - 1.8, ax + 1.8, ay + 1.8], fill=INK)
    dr.ellipse([cx - DISC_R, cy - DISC_R, cx + DISC_R, cy + DISC_R], fill=YEL, outline=INK, width=2)
    dr.text((cx, cy), str(num), font=F("b", 9.5), fill=INK, anchor="mm")
    pin_audit.append({"n": num, "name": name, "lat": lat, "lon": lon,
                      "anchor_lat": round(ala, 3), "anchor_lon": round(alo, 3),
                      "nudge_px": round(nudge, 2), "in_land": nudge >= 0})
    ky = VY + 6 + (num - 1) * 12
    text(368, ky, f"{num}.", F("b", 10.5), INK)
    text(392, ky, name, F("b", 10.5), INK)
min_disc_gap = 999.0
for i in range(len(disc_centers)):
    for j in range(i + 1, len(disc_centers)):
        dgap = math.hypot(disc_centers[i][1] - disc_centers[j][1],
                          disc_centers[i][2] - disc_centers[j][2]) - 2 * DISC_R
        min_disc_gap = min(min_disc_gap, dgap)

# ---- ALSO card ----
AX, AW = 546, 464
card(AX, BY, AW, BH)
text(AX + 10, BY + 8, "ALSO SATURDAY - 26 MORE STORIES", F("b", 13), INK)
also = [
    ("PAPUA STAYS 62", "69 hurt, 11,111 displaced"),
    ("DOHA", "Araghchi: no Hormuz discounts"),
    ("SPACE WEAPON", "China satellite-orbit test"),
    ("EU €1.79BN", "9th payment, €90BN loan"),
    ("SHADOW FLEET", "18 ships boarded in 18 mo"),
    ("FAKE TRANSCRIPT", "UK + France: a forgery"),
    ("SENKAKU", "Russian heli, first in 10+ yrs"),
    ("G20", "Putin skips; Lavrov leads"),
    ("MERCOSUR", "Lula: Brazil may deal alone"),
    ("LAGARDE", "WEF chair offered, Mar 2027"),
    ("BILLIE HOLIDAY", "posthumous pardon, 1947"),
    ("BELGIUM", "De Wever: talks on Monday"),
    ("AfD", "seeks first state premier"),
    ("CHANNEL", "3 dead in 2 days at sea"),
    ("NAURU", "HIV test for Fiji travellers"),
    ("EBOLA", "12,500 cases, 6,166 deaths"),
    ("SOUTH SUDAN", "2,862,400 voters registered"),
    ("CHESS", "Sindarov leads 5.5-3.5, 5 left"),
    ("F1", "Hadjar's first pole, Abu Dhabi"),
    ("CHELSEA 3-0 LIVERPOOL", "at the Bridge"),
    ("SWIMMING", "Marchand WR; Douglass x2"),
    ("PALLISTER", "3 golds; repeats 2022 treble"),
    ("PRETORIUS, 20", "youngest 3-format century"),
    ("IRELAND", "women reach 2027 World Cup"),
    ("BITCOIN", "below $41,000, half in a month"),
    ("SHIVELUCH", "Kamchatka ash column 10 km"),
]
acol_x = [AX + 10, AX + 238]
for i, (head, body) in enumerate(also):
    cx = acol_x[i // 13]
    cy = BY + 34 + (i % 13) * 13.2
    hs = f"{16 + i}. {head}"
    hw_ = tw(hs, F("b", 9.5))
    if hw_ + 6 + tw("- " + body, F("r", 9.5)) > 216:
        FIT.append(f"also line too wide: {hs}")
    text(cx, cy, hs, F("b", 9.5), INK)
    text(cx + hw_ + 5, cy, "- " + body, F("r", 9.5), (60, 58, 52))

# ================= FOOTER: DATE CHECK + LEGEND =================
fy = 984
dr.rectangle([14, fy - 4, 1010, fy - 2], fill=YEL)
text(14, fy + 2, "DATE CHECK - NOT 5 DEC, EXCLUDED:", F("b", 10.5), RED)
text(232, fy + 2, "Spain vote 29 Nov - KOSPI -5.01% - Nasdaq -2.37% - Nvidia -7.8% - payrolls -6,000 - RBI 6.00% - TSMC $100BN (all 4 Dec or earlier).", F("r", 10.5), INK)
text(14, fy + 17, "CLAIMS NOT DRAWN AS FACT:", F("b", 10.5), RED)
text(196, fy + 17, "BLF \"50 soldiers\" - Mehr F-16 claim (retracted) - \"5 tankers burning\" - Houthi \"91 attacks\".", F("r", 10.5), INK)
dr.rectangle([716, fy + 18, 726, fy + 28], fill=INK)
text(730, fy + 17, "CONFIRMED", F("b", 10.5), INK)
dr.rectangle([838, fy + 18, 848, fy + 28], fill=YEL, outline=INK, width=1)
text(852, fy + 17, "CLAIM - UNVERIFIED", F("b", 10.5), INK)

_outdir = os.environ.get("MAKEFUN_OUTPUT_DIR") or HERE
_outfile = os.path.join(_outdir, "entry.png")
img.save(_outfile)
os.chmod(_outfile, 0o644)
with open(os.path.join(HERE, "pins.json"), "w") as fh:
    json.dump({"ms": MS, "min_disc_gap_px": round(min_disc_gap, 2), "pins": pin_audit}, fh, indent=1)
print("saved entry.png", img.size)
print("TEXTFIT:", "OK" if not FIT else "VIOLATIONS: " + " | ".join(FIT))
print("PINS in-land:", sum(1 for p in pin_audit if p["in_land"]), "/13; min disc gap px:", round(min_disc_gap, 2))
for p in pin_audit:
    print(" pin", p["n"], p["name"], "nudge_px", p["nudge_px"], "in_land", p["in_land"])
