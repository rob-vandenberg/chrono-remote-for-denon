# SPDX-License-Identifier: AGPL-3.0-only
# Chrono Remote for Denon, a system tray remote control for Denon AV receivers.
# Copyright (C) 2026 Rob Vandenberg <RobVandenberg64@gmail.com>
"""Draws the fronts of the receivers in art/models/, as SVGs of plain shapes: the sizes, places and light of every model
stand in the table MODELS. It needs PySide6 (for the shapes of the letters); the program itself does not need it.
Usage: python3 tools/draw_receivers.py"""
import math, os, random, sys
os.environ["QT_QPA_PLATFORM"] = "offscreen"
from PySide6.QtGui import QFont, QFontDatabase, QGuiApplication, QPainterPath

# --- Version ------------------------------------------------------------
__version__ = "draw_receivers.py 3.0.61"

# --- Version history ----------------------------------------------------
# v3.0.61: Five more receivers: AVC-X4700H, AVC-X3800H, AVR-X1700H, AVC-S660H and DRA-800H
# v3.0.58: Initial release

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
app = QGuiApplication(sys.argv)
FAMILY = QFontDatabase.applicationFontFamilies(QFontDatabase.addApplicationFont(ROOT + "/fonts/NotoSans-Regular.ttf"))[0]
rnd = random.Random(39)
out, defs = [], []
n = lambda v: f"{v:.2f}".rstrip("0").rstrip(".")
grey = lambda v: "#" + f"{max(0, min(255, round(v))):02x}" * 3
add = out.append

def rect(x, y, w, h, fill, extra=""):
    add(f'<rect x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}" fill="{fill}" {extra}/>')
def circle(x, y, r, fill, extra=""):
    add(f'<circle cx="{n(x)}" cy="{n(y)}" r="{n(r)}" fill="{fill}" {extra}/>')
def gradient(name, stops, vertical=True):
    end = 'x2="0" y2="1"' if vertical else 'x2="1" y2="0"'
    defs.append(f'<linearGradient id="{name}" x1="0" y1="0" {end}>' + "".join(
        f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops) + "</linearGradient>")
def radial(name, stops):
    defs.append(f'<radialGradient id="{name}" cx="0.5" cy="0.5" r="0.5">' + "".join(
        f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o, c, a in stops) + "</radialGradient>")
def text(words, x, y, height, fill="#b4b4b4", middle=True, stretch=112):
    """Text as shapes, so that it looks the same on every computer."""
    font = QFont(FAMILY); font.setPixelSize(100); font.setStretch(stretch)
    path = QPainterPath(); path.addText(0, 0, font, words); box = path.boundingRect()
    k = height / 71.4; left = x - (box.width() / 2 + box.x()) * k if middle else x
    d, i = [], 0
    while i < path.elementCount():
        e = path.elementAt(i); p = lambda q: f"{n(left + q.x * k)} {n(y + q.y * k)}"
        if e.isMoveTo(): d.append("M" + p(e))
        elif e.isLineTo(): d.append("L" + p(e))
        else: d.append("C" + " ".join(p(path.elementAt(i + j)) for j in range(3))); i += 2
        i += 1
    add(f'<path d="{"".join(d)}" fill="{fill}"/>')
    return left + box.right() * k

# --- The knobs: a conical gradient of thin slices ---------------------------------------------------------------------
def light(stops, angle):
    """The grey at an angle (0 right, 90 down); eased between the stops; two stops on one angle make a sharp edge."""
    ring = stops + [(stops[0][0] + 360, stops[0][1])]
    angle = (angle - stops[0][0]) % 360 + stops[0][0]
    for (a, v), (b, w) in zip(ring, ring[1:]):
        if a <= angle < b:
            t = (angle - a) / (b - a); t = t * t * (3 - 2 * t)
            return v + (w - v) * t
    return ring[-1][1]
def cone(cx, cy, r, stops, slices, grain):
    circle(cx, cy, r, "#777")
    step = 360 / slices
    for i in range(slices):
        a, b = math.radians(i * step), math.radians((i + 1.7) * step)  # reaches under the next one: no seams
        v = light(stops, (i + .5) * step) + rnd.uniform(-grain, grain)
        add(f'<path d="M{n(cx)} {n(cy)}L{n(cx + r * math.cos(a))} {n(cy + r * math.sin(a))}'
            f'L{n(cx + r * math.cos(b))} {n(cy + r * math.sin(b))}Z" fill="{grey(v)}"/>')

# --- Letters of dots, and the light on the knobs ----------------------------------------------------------------------
DOTS = {"S": "0e11100e01110e", "t": "08081c08080906", "e": "00000e111f100e", "r": "00001619101010", "o": "00000e1111110e",
        "M": "111b1515111111", "d": "01010d1311110f", "i": "04000c0404040e", "a": "00000e010f110f", "P": "1e11111e101010",
        "l": "0c04040404040e", "y": "000011110f010e", "u": "0000111111130d", "s": "00000f100e011e", "c": "00000e1110110e", " ": "0" * 14}
def dots(words, x, y, size):
    for letter in words:
        rows = DOTS[letter]
        for r in range(7):
            bits = int(rows[2 * r:2 * r + 2], 16)
            for c in range(5):
                if bits >> (4 - c) & 1: rect(x + c * size, y + r * size, size * .84, size * .84, "#bcd3d8")
        x += 6 * size
SEGMENTS = {"4": "bcfg", "0": "abcdef"}
def digit(which, x, y, w, h):
    t = .55; box = {"a": (0, 0, w, t), "d": (0, h - t, w, t), "g": (0, h / 2 - t / 2, w, t), "f": (0, 0, t, h / 2),
                    "e": (0, h / 2, t, h / 2), "b": (w - t, 0, t, h / 2), "c": (w - t, h / 2, t, h / 2)}
    for s in SEGMENTS[which]:
        a, b, c, d = box[s]; rect(x + a, y + b, c, d, "#a9c0c6")
def forty(x, y):
    digit("4", x, y, 3.4, 7.6); digit("0", x + 4.6, y, 3.4, 7.6); digit("0", x + 9.4, y, 2.2, 4.2)

LIGHT = {  # angle (0 right, 90 down) and grey; two stops on one place make a sharp edge
    "s1": [(4, 160), (26, 96), (48, 58), (52, 84), (84, 118), (98, 172), (112, 108), (128, 66), (128, 48), (152, 78), (166, 120),
           (177, 232), (188, 176), (212, 104), (225, 48), (225, 88), (258, 112), (277, 184), (292, 112), (310, 78), (326, 60),
           (326, 46), (342, 104), (355, 196)],
    "v1": [(0, 172), (14, 100), (32, 46), (33, 122), (58, 150), (71, 206), (84, 134), (108, 96), (112, 56), (130, 48), (131, 62),
           (150, 88), (164, 158), (176, 222), (190, 138), (206, 72), (214, 42), (215, 128), (240, 146), (254, 210), (268, 140),
           (288, 94), (290, 62), (312, 52), (313, 40), (330, 92), (342, 152), (352, 216)],
    "s2": [(2, 190), (18, 116), (40, 52), (41, 98), (68, 136), (94, 204), (116, 132), (138, 82), (139, 46), (158, 100), (178, 206),
           (194, 128), (216, 50), (217, 92), (246, 122), (274, 200), (294, 122), (322, 70), (323, 44), (344, 104)],
    "v2": [(4, 122), (26, 48), (27, 112), (56, 146), (78, 212), (98, 142), (134, 108), (138, 44), (156, 96), (174, 204), (190, 122),
           (204, 46), (205, 104), (238, 132), (262, 208), (282, 136), (316, 92), (318, 42), (332, 96), (350, 196)],
    "soft": [(0, 176), (20, 100), (42, 52), (43, 104), (70, 148), (96, 164), (128, 116), (136, 58), (156, 92), (180, 178), (200, 104),
             (222, 48), (223, 76), (252, 92), (276, 140), (300, 82), (322, 44), (323, 60), (344, 112)],
    "flat": [(352, 214), (366, 116), (394, 54), (395, 120), (424, 158), (478, 160), (504, 122), (505, 48), (520, 100), (532, 216),
             (548, 118), (567, 52), (568, 118), (596, 164), (660, 164), (682, 126), (683, 46), (698, 96)],
    "fan": [(322, 46), (323, 104), (346, 84), (388, 66), (406, 48), (408, 130), (450, 176), (484, 134), (486, 44), (508, 66), (540, 108),
            (572, 52), (574, 120), (626, 152), (678, 118)]}

TUNER = [(.5, "-"), (1, "TUNER\nPRESET CH"), (1.5, "+")]
ZONES = [(2.5, "ZONE2\nON/OFF"), (3.5, "ZONE2\nSOURCE"), (4.5, "DIMMER"), (5.5, "STATUS")]
PURE = [(.5, "PURE DIRECT"), (1.5, "SOUND MODE")]
ZONE_FIRST = [(.5, "ZONE2\nON/OFF"), (1.5, "ZONE2\nSOURCE"), (2.5, "-"), (3, "TUNER\nPRESET CH"), (3.5, "+")]
SMALL = [((0, 3.9, "QUICK SELECT"), ["1  CBL/SAT", "2  DISC", "3  GAME", "4  MUSIC"]),
         ((6.05, 10, "SOUND MODE"), ["MOVIE", "MUSIC", "GAME", "PURE"])]
AMP, REC, STEREO = "INTEGRATED NETWORK AV AMPLIFIER", "INTEGRATED NETWORK AV RECEIVER", "NETWORK STEREO RECEIVER"

# Heights and places in the picture's own units, 640 wide. body: left, right, top, bottom; panel: left, right, top;
# knobs: x, y, ring, face, light, turned by, strength, and how far the face lies from the ring's middle.
MODELS = {
 "AVC-A10H": dict(h=290, body=(4.5, 637, 6, 262), panel=(148.5, 493, 39), bezel=(161, 481, 55, 108, 122), bar=(124, 130, "dim"),
    door=246, left=(78.5, 89.5, 38, 30.5, "soft", 0, .95), right=(563, 88.5, 48.5, 40, "soft", 6, .85), source=161, led=(198, "#fff"),
    power=(208, 226), feet=(36, 117, 525, 605, 284, "beam"), base=243.5, tag=AMP, tone=.88),
 "AVC-A1H": dict(h=284, body=(1.5, 638.5, 4, 260), panel=(146.5, 493, 36.5), bezel=(159, 481, 52.5, 104.5, 120.5), bar=(122, 128, "silver"),
    door=245, left=(76.5, 86.8, 37, 31, "s2", 0, 1), right=(564, 86, 48, 40.5, "v2", 0, 1), source=159, led=(196, "#d8f56a"),
    power=(206, 224), feet=(33, 118, 522, 607, 282, "matte"), base=242.5, tag=AMP),
 "AVC-X6800H": dict(h=249, body=(2.5, 636.5, 4, 218), panel=(148, 492, 36.5), bezel=(159.5, 481, 49, 100.5, 112.5), bar=(114, 118, "grey"),
    door=210, left=(78.5, 81, 36.5, 30, "s2", 0, .92), right=(562, 82, 47.5, 40, "v1", 0, .9), source=140, led=(159, "#d8f56a"),
    power=(169, 186.5), feet=(31.5, 116, 522, 604, 240, "beam"), base=205, tag=AMP),
 "AVC-X4800H": dict(h=245, body=(2.5, 638, 2, 217), panel=(148.5, 492.5, 35), glass=110, bar=(110.8, 116, "silver"), two=True,
    door=207, left=(78.5, 80, 36.5, 31, "s2", -8, .98), right=(563, 79.5, 47, 40.5, "v2", -5, .95), source=139.7, led=(157, "#fff"),
    power=(169, 184.5), feet=(35, 120, 521, 604, 241, "beam"), base=203.5, tag=REC, tone=1.12),
 "AVC-X3900H": dict(h=241, body=(2.5, 637, 3, 215.5), panel=(147.5, 492.5, 33.5), glass=106.5, keys=(107.3, 115.7, "light"),
    labels=(126.4, PURE + ZONES), door=205, left=(78.3, 79, 37, 29.3, "s1", 0, 1), right=(561, 79.3, 47.3, 37.3, "v1", 0, 1), source=138,
    led=(157.3, "#d8f56a"), power=(167.5, 185), sockets=185, feet=(35, 118, 522, 605, 239, "band"), base=204, tag=AMP),
 "AVR-X2900H": dict(h=242, body=(2, 637.5, 4, 216.5), panel=(147, 492.5, 34.5), glass=107, keys=(108, 116, "light"),
    labels=(126.7, TUNER + ZONES), door=206, left=(77.3, 80, 37, 30, "s1", 2, 1), right=(562, 80, 48, 40, "v1", 3, 1), source=137.5,
    led=(158, "#d8f56a"), power=(167, 186), sockets=186, feet=(31.5, 116, 524, 608, 240, "band"), base=203.5, tag=REC),
 "AVR-X2800H": dict(h=249, body=(2.5, 636.5, 5, 216), panel=(148, 491.5, 35.5), glass=107.5, keys=(108.5, 117, "dark"), bar=(119, 124.5, "silver"),
    labels=(131, TUNER + ZONES), door=206.5, left=(77.5, 81, 36.8, 30, "s2", 0, 1), right=(561, 81.5, 47.5, 40.5, "v2", 0, 1), source=137.8,
    led=(159, "#d8f56a"), power=(167, 186.5), sockets=186.5, feet=(33, 117, 522, 607, 240, "band"), base=203, tag=REC),
 "AVC-X2850H": dict(h=240, body=(2.5, 636, 2, 214), panel=(148, 491.5, 33.5), glass=105, keys=(106, 114.8, "dark"), bar=(117, 122, "silver"),
    labels=(129, PURE + ZONES), door=204, left=(77.5, 78.5, 36.8, 30, "s2", 3, 1), right=(561, 79, 47.5, 40.5, "v2", 2, 1), source=135.5,
    led=(157, "#d8f56a"), power=(165, 184.5), sockets=184, feet=(33, 117, 521.5, 606, 237, "band"), base=201, tag=AMP),
 "AVR-X3500H": dict(h=239.4, body=(.3, 639.7, 1, 216.5), panel=(146.5, 493.5, 34), glass=106, keys=(107.5, 115.6, "dark"), bar=(118.5, 123, "silver"),
    labels=(130.6, TUNER + ZONES), door=207, left=(77, 78.5, 36, 29.3, "flat", 0, .86, -2, 3), right=(563.5, 79, 47.5, 40, "flat", 0, .9, 1.5, 3.4),
    source=136.4, led=(158, "#d8f56a"), power=(166, 186), sockets=187, aux=True, feet=(32, 116, 524, 609, 238, "beam"), base=203.5, tag=REC, tone=.66),
 "AVR-X1800H": dict(h=224, body=(2.5, 636, 4.5, 202.5), panel=(147.5, 491.5, 31.5), glass=99, keys=(100, 108.8, "dark"), bar=(111, 116, "silver"),
    labels=(122.5, TUNER + ZONES), door=192, left=(77.5, 77, 36, 30.5, "s2", 2, 1), right=(562, 77, 47, 40, "v2", 1, 1), source=134.5,
    led=(144.5, "#d8f56a"), power=(154, 172.5), sockets=172.5, feet=(31.5, 116.5, 523, 607, 219, "beam"), base=192, tag=REC),
 "AVC-S670H": dict(h=225, body=(2.5, 634.5, 4, 200), panel=(147.5, 491, 30.5), glass=97.5, keys=(98.5, 107.4, "dark"), bar=(109.5, 114, "silver"),
    inner=(93.3, [(.5, "INTERNET\nRADIO"), (1.5, "CURSOR\nDOWN"), (2.5, "CURSOR\nUP"), (3.5, "ENTER"), (4.5, "LEFT"), (5.5, "RIGHT"), (6.5, "BACK"),
    (7.5, "SETUP"), (8.5, "DIMMER"), (9.5, "STATUS")]), small=(117.5, 123.3, 136), door=190.5, left=(78, 75.5, 36.5, 29.5, "s2", 0, .98),
    right=(559.5, 76.5, 48, 40, "v2", 0, .98), source=133, led=(143, "#d8f56a"), power=(152.5, 170.5), sockets=170.5, feet=(31, 117, 520, 605, 217, "beam"),
    base=188.3, tag=AMP),
 "AVR-S970H": dict(h=243, body=(1.5, 638.5, 2, 216), panel=(147, 493, 33.5), glass=106.5, keys=(107.5, 116, "dark"), bar=(118, 122.6, "silver"),
    inner=(101, ZONE_FIRST + [(4.5, "-"), (5, "TUNE"), (5.5, "+"), (6.5, "BAND"), (7.5, "MODE"), (8.5, "DIMMER"), (9.5, "STATUS")]),
    small=(125.6, 131.4, 143.8), door=206, left=(77.5, 79, 36.5, 30, "s2", 0, 1), right=(564, 79.5, 48, 40, "v1", 4, .95), source=136,
    led=(158, "#b9f048"), power=(166, 185.5), sockets=185.5, feet=(32, 117, 524, 609, 240, "beam"), base=201, tag=REC),
 "AVC-X4700H": dict(h=240, body=(2, 637.5, 2, 216.5), panel=(146.5, 493.5, 35), glass=112, bar=(112.6, 117.2, "silver"), two=True,
    door=208.5, left=(78.3, 80.3, 37, 30, "fan", 0, 1.05, -2, 2.7), right=(561.8, 80.5, 47.5, 40, "fan", 0, 1.02, 1.5, 3.6), source=138.8,
    led=(157.7, "#d8f56a"), power=(167.7, 185.7), feet=(33.7, 118.3, 521.5, 606, 237.3, "beam"), base=203.3, tag=AMP, tone=.86),
 "AVC-X3800H": dict(h=243.5, body=(2, 638, 2.5, 215.7), panel=(147.5, 492.5, 34), glass=106.5, keys=(107.2, 116.2, "dark"), bar=(118, 122.8, "silver"),
    labels=(130, PURE + ZONES), door=205.3, left=(77.7, 79.3, 37, 30, "s2", 0, 1), right=(563, 80, 47.5, 40, "v2", 0, 1), source=135.6,
    led=(157.3, "#d8f56a"), power=(165.3, 185), sockets=185, feet=(34.7, 119, 521.3, 605.5, 241.5, "band"), base=201.3, tag=AMP),
 "AVR-X1700H": dict(h=220.5, body=(2.5, 636.5, 2, 200.2), panel=(147.5, 492, 29), glass=97, keys=(97.6, 106.4, "dark"), bar=(108, 112.8, "silver"),
    labels=(119, TUNER + ZONES), door=190, left=(77, 75.2, 36.5, 30, "s2", -4, 1), right=(562.5, 74.8, 47.5, 39.8, "v2", -4, 1), source=131.5,
    led=(141.7, "#d8f56a"), power=(151.2, 169.7), sockets=169.7, feet=(31.3, 114.8, 525, 608.3, 218.6, "beam"), base=189.3, tag=REC),
 "AVC-S660H": dict(h=220.5, body=(2, 638, 2, 199.7), panel=(147.5, 492.5, 28.3), glass=95.8, keys=(96.4, 105.4, "dark"), bar=(107.5, 111.8, "silver"),
    inner=(90.7, [(.5, "INTERNET\nRADIO"), (1.5, "CURSOR\nDOWN"), (2.5, "CURSOR\nUP"), (3.5, "ENTER"), (4.5, "LEFT"), (5.5, "RIGHT"), (6.5, "BACK"),
    (7.5, "SETUP"), (8.5, "DIMMER"), (9.5, "STATUS")]), small=(115.7, 121.8, 134.7), door=189.7, left=(77.5, 73.3, 37, 30, "s2", -3, 1),
    right=(562.5, 73.4, 47.7, 39.5, "v2", -3, 1), source=131.4, led=(141.5, "#d8f56a"), power=(151, 169.3), sockets=169.3,
    feet=(31.3, 114.5, 525, 608, 218.5, "beam"), base=187, tag=AMP),
 "DRA-800H": dict(h=219, body=(2, 638, 2, 200.2), panel=(147.5, 492.5, 29), glass=97.8, keys=(98.3, 107.3, "dark"), bar=(108.7, 113.3, "silver"),
    labels=(120.4, ZONE_FIRST + [(4.5, "SPEAKERS"), (5.5, "STATUS")]), door=191, left=(78.3, 74.3, 37, 30, "fan", 0, .95, -2.2, 3.3),
    right=(561.7, 74, 47.5, 39.8, "fan", 0, .95, 3.4, 4.3), source=132.3, volume="VOLUME", led=(142.3, "#4be622"), power=(152, 170.5), sockets=170.5,
    tones=True, music=True, feet=(33, 116.7, 521.7, 605.5, 217, "beam"), base=189, tag=STEREO, tone=.68),
 "DRA-900H": dict(h=225, body=(1.5, 638, 3, 201), panel=(147.5, 491.5, 30), glass=98, keys=(99, 108, "dark"), bar=(109.5, 114, "silver"),
    labels=(120.4, ZONE_FIRST + [(4.5, "SPEAKERS"), (5.5, "STATUS")]), door=191, left=(77, 75.5, 36.5, 30.5, "soft", 4, 1), right=(564, 75, 47, 40, "soft", -14, 1),
    source=133, volume="VOLUME", led=(143, "#9fe83a"), power=(153, 171), sockets=171, tones=True, music=True, feet=(28.5, 114.5, 523, 609, 221, "beam"),
    base=189.5, tag=STEREO)}

def brushed(x0, x1, y0, y1):
    for _ in range(round((x1 - x0) * (y1 - y0) / 118)):
        x = rnd.uniform(x0 - 40, x1 - 12); a, b = max(x0, x), min(x1, x + rnd.uniform(25, 150))
        if b - a < 6: continue
        fill, strength = ("#fff", rnd.uniform(.02, .075)) if rnd.random() < .5 else ("#000", rnd.uniform(.06, .22))
        rect(a, rnd.uniform(y0, y1), b - a, rnd.uniform(.25, .65), fill, f'fill-opacity="{strength:.3f}"')
def small_knob(x, y, ring, face, turn=0):
    circle(x, y, ring, "#080808"); circle(x, y, ring - .3, "none", 'stroke="#5c5c5c" stroke-width="0.400"')
    cone(x, y, face, [(a + turn, v) for a, v in LIGHT["s1"]], 72, 6); circle(x, y, face, "url(#edge)")
def right_text(words, right, y, height, fill, stretch=112):
    font = QFont(FAMILY); font.setPixelSize(100); font.setStretch(stretch)
    path = QPainterPath(); path.addText(0, 0, font, words); left = right - path.boundingRect().right() * height / 71.4
    text(words, left, y, height, fill, False, stretch); return left
def words_at(x, y, words, height=2.4):
    if words in "-+":
        rect(x - 1.7, y - .3, 3.4, .6, "#a8a8a8")
        if words == "+": rect(x - .3, y - 1.7, .6, 3.4, "#a8a8a8")
        return
    lines = words.split("\n")
    for i, line in enumerate(lines): text(line, x, y + height / 2 + (i - (len(lines) - 1) / 2) * 3.4, height)

def receiver(name, m):
    global rnd
    rnd = random.Random(name); out.clear(); defs.clear()
    x0, x1, top, bottom = m["body"]; L, R, P = m["panel"]; W = (R - L) / 10; tone = m.get("tone", 1) * .9
    shade = lambda v: grey(v * tone)
    # The feet
    a, b, c, d, end, kind = m["feet"]
    gradient("foot", {"band": [(0, "#0c0c0c"), (.14, "#141414"), (.17, "#5a5a5a"), (.25, "#8c8c8c"), (.35, "#4c4c4c"), (.37, "#0a0a0a"), (.66, "#101010"),
                               (.69, "#5c5c5c"), (.77, "#8a8a8a"), (.84, "#484848"), (.86, "#0b0b0b"), (1, "#161616")],
                      "beam": [(0, "#0e0e0e"), (.1, "#222"), (.24, "#a2a2a2"), (.36, "#262626"), (.5, "#121212"), (.62, "#1c1c1c"), (.74, "#949494"), (.88, "#242424"), (1, "#0c0c0c")],
                      "matte": [(0, "#121212"), (.3, "#2b2b2b"), (.7, "#262626"), (1, "#0f0f0f")]}[kind], False)
    for u, v in ((a, b), (c, d)):
        add(f'<path d="M{n(u)} {n(bottom - 3)}H{n(v)}V{n(end - 3)}q0 3 -3 3H{n(u + 3)}q-3 0 -3 -3z" fill="url(#foot)"/>')
        rect(u + 1, bottom, v - u - 2, 2.2, "#000", 'fill-opacity="0.45"')
    # The box
    gradient("body", [(o, shade(v)) for o, v in ((0, 78), (.12, 71), (.4, 52), (.7, 38), (1, 31))])
    add(f'<path d="M{n(x0)} {n(top)}H{n(x1)}V{n(bottom - 7.5)}q0 7.500 -7.500 7.500H{n(x0 + 7.5)}q-7.500 0 -7.500 -7.500z" fill="url(#body)"/>')
    radial("glow", [(0, "#fff", .15 * tone), (1, "#fff", 0)])
    add(f'<ellipse cx="310" cy="{n(top + 16)}" rx="250" ry="{n((P - top) / 2 + 1)}" fill="url(#glow)"/>')
    brushed(x0 + .5, x1 - .5, top + 1.5, bottom - 8)
    gradient("side", [(0, shade(96)), (.6, shade(50)), (1, shade(32))])
    rect(x0, top - .6, x1 - x0, .9, shade(141)); rect(x0, top, .7, bottom - top - 7, "url(#side)"); rect(x1 - .7, top, .7, bottom - top - 7, "url(#side)")
    # The display
    rect(L - 1.2, P - .5, R - L + 2.4, bottom - P + .5, "#0b0b0b", 'rx="1.500"')
    if "bezel" in m:
        bl, br, bt, bb, glass = m["bezel"]
        gradient("bezel", [(0, shade(30)), (.2, shade(48)), (.8, shade(42)), (1, shade(34))])
        rect(L, P + 1, R - L, glass - P - 1, "url(#bezel)"); brushed(L, R, P + 2, glass - 1)
        rect(bl - .6, bt - .6, br - bl + 1.2, bb - bt + 1.2, "#000", 'rx="1.200"'); rect(bl, bt, br - bl, bb - bt, "#030303", 'rx="0.800"')
    else:
        glass = m["glass"]; bt, bb = P + 3, glass
        rect(L, P + 2, R - L, glass - P - 2, "#060606"); rect(L, P + 2.7, R - L, .9, "#8e8e8e")
    if "bezel" in m or m.get("two"):
        middle = (bt + bb) / 2 - (1 if "bezel" in m else -2)
        dots("Stereo", 290, middle - 7.5, 1.36); dots("Media Player", 269, middle + 6.5, 1.3); forty(388, middle - 14)
        rect(245, middle - 13, 15.5, 3.8, "#6f8389", 'rx="0.500"'); text("MULTI CH", 252.7, middle - 10.2, 1.9, "#050505")
        for i in range(3):
            for j in range(4):
                if not (i == 1 and j > 1) and not (i == 2 and j == 0): rect(383 + i * 6, middle + 3.5 + j * 4, 5.2, 3.2, "#9fc3cc", 'rx="0.400"')
    elif m.get("music"):
        dots("Stereo Music", 262, (bt + bb) / 2 - 1, 1.36); forty(381, (bt + bb) / 2 - 12)
        rect(243.5, (bt + bb) / 2 - 11, 8.4, 3.3, "#7e9298", 'rx="0.500"'); text("AUTO", 247.7, (bt + bb) / 2 - 8.3, 1.9, "#060606")
    else:
        y = (bt + bb) / 2 + (2.5 if "inner" not in m else -1.5)
        dots("Stereo", 246, y, 1.62); dots("Media", 338, y, 1.62); forty(382, y - 9)
        rect(246, y - 8, 8.4, 3.3, "#7e9298", 'rx="0.500"'); text("AUTO", 250.2, y - 5.3, 1.9, "#060606")
    # The keys, the bar and the door
    start = glass + 1
    if "keys" in m:
        k0, k1, kind = m["keys"]; start = k1 + 1.3
        gradient("key", [(0, "#c9c7c2"), (.18, "#b0aea9"), (.8, "#a5a39e"), (1, "#d2d0cb")] if kind == "light" else [(0, "#2c2c2c"), (.2, "#1b1b1b"), (1, "#151515")])
        for i in range(10):
            rect(L + i * W + .4, k0, W - .8, k1 - k0, "url(#key)")
            if kind == "dark": rect(L + i * W + .4, k0, W - .8, .5, "#474747")
    if "bar" in m:
        b0, b1, kind = m["bar"]; start = b1
        gradient("bar", {"silver": [(0, "#e2e0db"), (.3, "#c4c2bd"), (1, "#8f8d89")], "grey": [(0, "#a2a2a2"), (.4, "#7c7c7c"), (1, "#565656")],
                         "dim": [(0, "#161616"), (.7, "#262626"), (.8, "#6c6c6c"), (1, "#3a3a3a")]}[kind])
        rect(L, b0, R - L, b1 - b0, "url(#bar)")
    door = m["door"]
    gradient("door", [(0, shade(48)), (.35, shade(46)), (1, shade(37))])
    rect(L, start, R - L, door - start, "url(#door)"); brushed(L, R, start + 1, door - 1)
    rect(L, door, R - L, bottom - door, shade(66)); rect(L, door - .4, R - L, .8, "#191919")
    rect(L, start, .7, door - start, "#646464"); rect(R - .5, start, .7, bottom - start, "#707070")
    if "labels" in m or m.get("music"):
        rect(358, glass - 4.8, 48, .5, "#8a8a8a"); rect(440, glass - 4.8, 47, .5, "#8a8a8a"); text("QUICK SELECT", 423, glass - 3.5, 2.4)
    for place in ("labels", "inner"):
        for at, words in m.get(place, (0, []))[1]: words_at(L + at * W, m[place][0], words)
    if "labels" in m:
        for i, words in enumerate(["CBL/SAT", "DISC", "MEDIA", "MUSIC"]):
            x, y = L + (6.5 + i) * W, m["labels"][0]
            rect(x - 13, y - 3.2, 26, 6.4, "none", 'rx="0.800" stroke="#8c8c8c" stroke-width="0.500"')
            text(str(i + 1), x - 9.6, y + 1.35, 2.7); text(words, x + 2.5, y + 1.15, 2.3)
    if "small" in m:
        line, y, knobs = m["small"]
        for (u, v, title), names in SMALL:
            u, v = L + u * W + 3, L + v * W - 3; mid = (u + v) / 2
            rect(u, line, mid - 14 - u, .5, "#8a8a8a"); rect(mid + 14, line, v - mid - 14, .5, "#8a8a8a"); text(title, mid, line + 1.4, 2.4)
            for i, words in enumerate(names):
                x = L + ((0 if u < 300 else 6) + i + .5) * W; text(words, x, y + 1.2, 2.4); small_knob(x, knobs, 8.3, 5.9, i * 9)
    if "sockets" in m:
        y = m["sockets"]
        gradient("ring", [(0, "#f4f2ec"), (.6, "#d8d5cc"), (1, "#f6f4ee")] if not m.get("tones") else [(0, "#e9d9b4"), (.6, "#b08d4c"), (1, "#f0e3c4")])
        circle(182, y, 7.6, "#141414"); circle(182, y, 7, "url(#ring)"); circle(182, y, 4.7, "#0d0b0a"); text("PHONES", 182, y - 11.2, 2.6)
        if m.get("tones"):
            for x, words, turn in ((257.5, "BASS", 0), (319.5, "TREBLE", 12), (381.5, "BALANCE", -8)):
                small_knob(x, y, 15, 11.8, turn); text(words, x, y - 18.5, 2.6)
                if words == "BALANCE": text("LEFT", x - 14, y + 18, 2.2); text("RIGHT", x + 14, y + 18, 2.2)
                else: words_at(x - 10, y + 17, "-"); words_at(x + 10, y + 17, "+")
        else:
            circle(218.6, y, 4.7, "#8d8d8d"); circle(218.6, y, 3.7, "#262626"); circle(218.6, y, 2.7, "#060606"); text("SETUP MIC", 218.6, y - 11.2, 2.6)
        rect(448, y - 4, 20.4, 8.8, "#b5b2ab", 'rx="0.800"'); rect(449, y - 3.6, 18.4, 7.4, "#0c0a09"); rect(450.6, y - 1.8, 15.2, 2.5, "#3b3632")
        u = y - 11.8
        add(f'<path d="M453.800 {n(u)}h8M456.200 {n(u)}l1.600 -1.700h1.600M457.200 {n(u)}l1.600 1.600h1.600" fill="none" stroke="#b4b4b4" stroke-width="0.450"/>')
        circle(453.8, u, .8, "#b4b4b4"); text("5V/1A", 458.2, y + 14, 2.4)
        if m.get("aux"):
            add(f'<path d="M411 {n(y - 4)}h22v5l-3 3.600h-16l-3 -3.600z" fill="#0c0a09" stroke="#a9a69f" stroke-width="0.900"/>')
            rect(414.5, y - 1.6, 15, 2, "#3b3632"); text("AUX1", 422, y - 11.2, 2.6)
    # The knobs
    radial("shadow", [(0, "#000", .75), (.75, "#000", .5), (1, "#000", 0)])
    gradient("rim", [(0, "#1d1d1d"), (.5, "#0d0d0d"), (1, "#060606")])
    gradient("bevel", [(0, "#4a4a4a"), (.5, "#2c2c2c"), (1, "#151515")])
    gradient("lip", [(0, "#b8b8b8"), (.3, "#8a8a8a"), (.6, "#2a2a2a"), (1, "#101010")])
    radial("edge", [(0, "#000", 0), (.93, "#000", 0), (1, "#000", .38)])
    for cx, cy, ring, face, light_name, turn, gain, *shift in (m["left"], m["right"]):
        add(f'<ellipse cx="{n(cx)}" cy="{n(cy + ring * .2)}" rx="{n(ring * 1.13)}" ry="{n(ring * 1.13)}" fill="url(#shadow)"/>')
        circle(cx, cy, ring, "url(#rim)"); circle(cx, cy, ring - .3, "none", 'stroke="#3a3a3a" stroke-width="0.500"')
        fx, fy = (cx + shift[0], cy + shift[1]) if shift else (cx, cy)
        if shift: circle(fx - shift[0] * .35, fy - shift[1] * .8, face + .6, "url(#lip)")
        else: circle(cx, cy, face + 2.4, "url(#bevel)"); circle(cx, cy, face + .9, "#1a1a1a")
        cone(fx, fy, face, [(a + turn, (118 + (v - 118) * 1.18 - 7) * gain) for a, v in LIGHT[light_name]], 240, 5); circle(fx, fy, face, "url(#edge)")
        circle(fx, fy, face - .2, "none", 'stroke="#ddd" stroke-opacity="0.35" stroke-width="0.500"')
    x = m["left"][0]
    text("SOURCE SELECT", x, m["source"], 2.8); text(m.get("volume", "MASTER VOLUME"), 561, m["source"], 2.8)
    y, colour = m["led"]
    radial("led", [(0, colour, .5), (1, colour, 0)]); circle(x, y, 4.4, "url(#led)"); circle(x, y, 2, colour); circle(x, y - .2, .9, "#fbffe8")
    y, button = m["power"]
    add(f'<path d="M{n(x - 1.4)} {n(y - 1.3)}a2.300 2.300 0 1 0 2.800 0M{n(x)} {n(y - 2.6)}v2.700" fill="none" stroke="#b4b4b4" stroke-width="0.550"/>')
    circle(x, button, 10.2, "#0a0a0a"); circle(x, button, 9.9, "none", 'stroke="#7c7c7c" stroke-width="0.500"')
    cone(x, button, 8.6, [(a + m["left"][5], v) for a, v in LIGHT["s1"]], 90, 6); circle(x, button, 8.6, "url(#edge)")
    end = right_text(name, 620, m["base"], 3.9, "#cfcfcf", 108) - 2.5
    right_text(m["tag"], end, m["base"], 2.7, "#a8a8a8")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 {n(m["h"])}" width="640" height="{n(m["h"])}">'
            f'<defs>{"".join(defs)}</defs>{"".join(out)}</svg>')

for one, m in MODELS.items():
    with open(f"{ROOT}/art/models/{one}.svg", "w") as file:
        file.write(receiver(one, m))
    print(one)
