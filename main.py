"""Render a fixed, source-verified newspaper using only Pillow and stdlib.

Run: python3 main.py
The seven illustrations are drawn here; there are no external image assets.
See SOURCES.md for article dates, original URLs, and the timezone qualification.
"""

from dataclasses import dataclass
from functools import lru_cache
from hashlib import sha256
from io import BytesIO
from pathlib import Path
import os
import random

from PIL import Image, ImageDraw, ImageFont


WIDTH = HEIGHT = 1024
SCALE = 3
SEED = 20261207
DATE = "7 December 2026"
MASTHEAD_DATE = "Monday 7 December 2026"
PAPER = (246, 241, 229)
INK = "#183239"
MUTED = "#52615d"
RULE = "#adb2a4"
RED = "#b4442f"
SAGE = "#738773"
PALE = "#dce2d5"
OCHRE = "#d7a353"
FONT_ROOT = Path("/usr/share/fonts/truetype/dejavu")


@lru_cache(maxsize=None)
def font(size, style="sans"):
    """Use installed fonts only, with a fixed layout engine and file order."""
    names = {
        "sans": "DejaVuSans.ttf",
        "bold": "DejaVuSans-Bold.ttf",
        "serif": "DejaVuSerif.ttf",
        "headline": "DejaVuSerif-Bold.ttf",
    }
    path = FONT_ROOT / names[style]
    if not path.is_file():
        raise RuntimeError(f"Required system font is missing: {path}")
    return ImageFont.truetype(
        str(path), round(size * SCALE), layout_engine=ImageFont.Layout.BASIC
    )


class Canvas:
    def __init__(self):
        # Small, seeded paper variations compress well and never change by run.
        rng = random.Random(SEED)
        paper = Image.new("RGB", (512, 512))
        paper.putdata([
            tuple(c + n for c in PAPER)
            for n in (rng.choice((-1, 0, 0, 0, 1)) for _ in range(512 * 512))
        ])
        self.image = paper.resize(
            (WIDTH * SCALE, HEIGHT * SCALE), Image.Resampling.BILINEAR
        )
        self.draw = ImageDraw.Draw(self.image)

    @staticmethod
    def point(point):
        return tuple(round(v * SCALE) for v in point)

    def rect(self, box, fill=None, outline=None, width=1):
        self.draw.rectangle(
            self.point(box), fill=fill, outline=outline,
            width=max(1, round(width * SCALE)),
        )

    def ellipse(self, box, fill=None, outline=None, width=1):
        self.draw.ellipse(
            self.point(box), fill=fill, outline=outline,
            width=max(1, round(width * SCALE)),
        )

    def polygon(self, points, fill, outline=None, width=1):
        self.draw.polygon(
            [self.point(p) for p in points], fill=fill, outline=outline,
            width=max(1, round(width * SCALE)),
        )

    def line(self, points, fill=INK, width=1):
        self.draw.line(
            [self.point(p) for p in points], fill=fill,
            width=max(1, round(width * SCALE)), joint="curve",
        )

    def arc(self, box, start, end, fill=INK, width=1):
        self.draw.arc(
            self.point(box), start, end, fill=fill,
            width=max(1, round(width * SCALE)),
        )

    def text(self, x, y, text, size, style="sans", fill=INK, anchor="lt"):
        self.draw.text(
            self.point((x, y)), text, font=font(size, style), fill=fill,
            anchor=anchor, stroke_width=0,
        )

    def text_width(self, text, size, style="sans"):
        return self.draw.textlength(text, font=font(size, style)) / SCALE

    def paragraph(self, x, y, text, width, size, leading, max_lines=4):
        words = text.split()
        lines = []
        line = ""
        for word in words:
            candidate = f"{line} {word}" if line else word
            if self.text_width(candidate, size) <= width:
                line = candidate
            else:
                if not line:
                    raise ValueError(f"Unbreakable word is too wide: {word}")
                lines.append(line)
                line = word
        if line:
            lines.append(line)
        if len(lines) > max_lines:
            raise ValueError(f"Copy exceeds its text box: {text!r}")
        for index, line in enumerate(lines):
            self.text(x, y + index * leading, line, size)
        return y + len(lines) * leading


class Scene:
    """Map original vector-like PIL primitives into a rectangular scene."""
    def __init__(self, canvas, box, height=90):
        self.c = canvas
        self.x, self.y, right, bottom = box
        self.sx = (right - self.x) / 320
        self.sy = (bottom - self.y) / height

    def point(self, p):
        return self.x + p[0] * self.sx, self.y + p[1] * self.sy

    def box(self, box):
        return (*self.point(box[:2]), *self.point(box[2:]))

    def rect(self, box, fill, outline=None, width=1):
        self.c.rect(self.box(box), fill, outline, width)

    def ellipse(self, box, fill, outline=None, width=1):
        self.c.ellipse(self.box(box), fill, outline, width)

    def polygon(self, points, fill, outline=None, width=1):
        self.c.polygon([self.point(p) for p in points], fill, outline, width)

    def line(self, points, fill=INK, width=1):
        self.c.line([self.point(p) for p in points], fill, width)

    def arc(self, box, start, end, fill=INK, width=1):
        self.c.arc(self.box(box), start, end, fill, width)

    def text(self, x, y, text, size, style="bold", fill=INK, anchor="lt"):
        px, py = self.point((x, y))
        self.c.text(px, py, text, size, style, fill, anchor)


def lead_scene(c, box):
    a = Scene(c, box, height=210)
    a.rect((0, 0, 320, 210), "#dce2d5")
    a.ellipse((228, 13, 294, 79), "#eed3a0")
    # Receding hills and the characteristic flat-roofed parliament building.
    a.polygon([(0, 122), (47, 104), (107, 115), (162, 91),
               (237, 107), (320, 83), (320, 210), (0, 210)], "#bbc6b4")
    a.rect((76, 70, 302, 78), INK)
    a.polygon([(78, 78), (294, 78), (279, 132), (93, 132)], "#eee8d8")
    for x in range(99, 280, 23):
        a.polygon([(x, 82), (x + 7, 82), (x + 4, 129), (x - 3, 129)], SAGE)
    a.rect((82, 132, 294, 139), INK)
    for y in (143, 149, 155):
        a.line([(67, y), (307, y)], "#859681", 1.1)
    # A pending ballot, rather than a depiction of a completed transfer of power.
    a.polygon([(58, 133), (177, 125), (212, 145), (94, 155)], RED)
    a.polygon([(58, 133), (94, 155), (94, 204), (58, 180)], "#923b2d")
    a.polygon([(94, 155), (212, 145), (212, 194), (94, 204)], "#c1583f")
    a.line([(110, 143), (169, 138)], INK, 5)
    a.polygon([(100, 29), (167, 40), (150, 138), (82, 126)], "#fbf6e9", INK, 1.2)
    a.line([(105, 81), (116, 93), (142, 64)], RED, 4)
    for x, y in ((28, 44), (45, 54), (25, 65), (49, 81), (274, 175),
                 (289, 183), (301, 169), (268, 193)):
        a.ellipse((x, y, x + 2, y + 2), INK)


def rates_scene(c, box):
    a = Scene(c, box)
    a.rect((0, 0, 320, 90), "#dce2d5")
    a.ellipse((261, 8, 297, 44), "#e7c58c")
    # A schematic Singapore skyline, homes, and an upward rate arrow.
    for x, top, w in ((11, 33, 18), (33, 18, 17), (55, 28, 20),
                      (82, 12, 13), (100, 24, 21), (129, 34, 14)):
        a.rect((x, top, x + w, 76), "#a9b9a8")
        for y in range(top + 7, 69, 13):
            a.line([(x + 5, y), (x + w - 4, y)], "#e9ebdf", 1)
    for x, y in ((150, 50), (204, 45), (258, 52)):
        a.rect((x, y, x + 38, 86), "#f1ead9", INK, 1)
        a.polygon([(x - 5, y), (x + 19, y - 21), (x + 43, y)], SAGE)
        a.rect((x + 15, y + 16, x + 24, 86), INK)
    a.line([(137, 45), (177, 35), (206, 40), (240, 24), (278, 14)], RED, 3)
    a.polygon([(278, 14), (265, 15), (273, 27)], RED)
    a.line([(0, 87), (320, 87)], INK, 1.2)


def phone_scene(c, box):
    a = Scene(c, box)
    a.rect((0, 0, 320, 90), "#e8decb")
    for x, y, r in ((25, 24, 11), (64, 44, 10), (106, 21, 12),
                     (226, 24, 11), (276, 47, 10)):
        a.ellipse((x - r, y - r, x + r, y + r), "#a9b6a4")
        a.arc((x - r * 1.6, y + 10, x + r * 1.6, y + 45), 180, 360, SAGE, 5)
    a.rect((137, 2, 199, 88), INK)
    a.rect((142, 8, 194, 80), "#f9f4e7")
    a.line([(158, 12), (178, 12)], SAGE, 2)
    a.arc((157, 24, 179, 50), 180, 360, RED, 3)
    a.rect((153, 38, 183, 63), RED)
    a.ellipse((166, 45, 171, 50), "#fcf4df")
    a.line([(168, 49), (168, 55)], "#fcf4df", 2)
    a.line([(156, 72), (180, 72)], SAGE, 2)
    a.line([(0, 88), (320, 88)], INK, 1)


def soil_scene(c, box):
    a = Scene(c, box)
    a.rect((0, 0, 320, 90), "#dce2d5")
    a.ellipse((27, 6, 57, 36), "#e9cc96")
    a.polygon([(0, 47), (77, 41), (151, 49), (219, 42),
               (320, 46), (320, 90), (0, 90)], "#8d694b")
    a.polygon([(0, 64), (96, 58), (166, 65), (320, 61),
               (320, 90), (0, 90)], "#be9570")
    a.polygon([(0, 79), (105, 73), (198, 81), (320, 75),
               (320, 90), (0, 90)], "#d4b899")
    for x in (65, 113, 159):
        a.line([(x, 51), (x, 20)], SAGE, 2.4)
        a.ellipse((x - 20, 18, x - 1, 29), SAGE)
        a.ellipse((x + 1, 10, x + 21, 22), SAGE)
        a.line([(x, 48), (x - 7, 66), (x - 3, 75)], "#ead3af", 1)
        a.line([(x, 55), (x + 8, 68)], "#ead3af", 1)
    a.polygon([(228, 6), (278, 6), (290, 19), (290, 78),
               (228, 78)], "#faf4e6", INK, 1)
    a.line([(278, 6), (278, 19), (290, 19)], RULE, 1)
    for y, end in ((29, 277), (38, 280), (47, 267)):
        a.line([(239, y), (end, y)], MUTED, 1)
    a.line([(241, 65), (249, 59), (258, 65), (278, 57)], RED, 1.7)
    for x, y in ((12, 66), (28, 80), (185, 70), (204, 83), (310, 79)):
        a.ellipse((x, y, x + 3, y + 2), "#7f6046")


def health_scene(c, box):
    a = Scene(c, box)
    a.rect((0, 0, 320, 90), "#d6e2dd")
    for y in (49, 64, 79):
        for x in range(8, 300, 34):
            a.arc((x, y, x + 23, y + 7), 10, 165, "#99b5ae", 1)
    a.ellipse((26, 51, 111, 75), "#e8d9b5")
    a.ellipse((189, 63, 271, 87), "#e8d9b5")
    a.line([(67, 57), (69, 29)], SAGE, 3)
    for end in ((52, 30), (85, 28), (54, 39), (86, 38)):
        a.line([(69, 29), end], SAGE, 2)
    a.polygon([(110, 33), (139, 27), (152, 10), (161, 11),
               (153, 29), (174, 31), (183, 25), (190, 27),
               (184, 38), (141, 37), (128, 42)], INK)
    a.ellipse((232, 5, 283, 56), "#f8f2e2", SAGE, 1.4)
    a.rect((253, 15, 263, 46), SAGE)
    a.rect((242, 26, 274, 36), SAGE)
    a.line([(101, 26), (114, 23)], RED, 1.5)
    a.line([(83, 28), (95, 26)], RED, 1.5)


def rugby_scene(c, box):
    a = Scene(c, box)
    a.rect((0, 0, 320, 90), "#dce2d5")
    a.polygon([(0, 32), (47, 15), (94, 30), (137, 18),
               (192, 35), (320, 31), (320, 90), (0, 90)], "#b4c1af")
    a.rect((0, 52, 320, 90), SAGE)
    a.line([(0, 85), (320, 85)], "#ecedda", 1)
    a.line([(60, 0), (60, 76)], "#f9f5e8", 3)
    a.line([(95, 0), (95, 76)], "#f9f5e8", 3)
    a.line([(59, 29), (96, 29)], "#f9f5e8", 3)
    a.rect((184, 8, 305, 52), INK)
    a.text(245, 17, "41–10", 23, fill="#f7eedc", anchor="mt")
    # Rugby ball, with a seam and laces.
    a.polygon([(124, 55), (141, 43), (159, 43), (177, 56),
               (159, 70), (140, 70)], "#efe2c3", INK, 1)
    a.line([(138, 53), (163, 53)], INK, 1)
    for x in (144, 150, 156):
        a.line([(x, 49), (x, 57)], INK, 1)


def music_scene(c, box):
    a = Scene(c, box)
    a.rect((0, 0, 320, 90), "#d8dcd0")
    a.polygon([(68, 0), (9, 84), (162, 84)], "#ebd8ae")
    a.polygon([(245, 0), (173, 84), (313, 84)], "#e9e3c9")
    a.rect((0, 81, 320, 90), INK)
    # Acoustic guitar silhouette, hole, strings, bridge, frets, and pegs.
    a.ellipse((96, 44, 156, 85), "#b67a41", INK, 1)
    a.ellipse((110, 28, 145, 66), "#bd864e", INK, 1)
    a.polygon([(123, 42), (130, 42), (137, 6), (129, 5)], "#75513d")
    a.polygon([(129, 6), (128, 0), (141, 0), (139, 10)], INK)
    a.ellipse((120, 48, 137, 65), INK)
    a.line([(116, 73), (138, 73)], INK, 2.5)
    for x in (123, 126, 129):
        a.line([(x, 72), (x + 9, 6)], "#e8cfa7", 0.55)
    a.line([(220, 28), (220, 81)], INK, 2)
    a.line([(205, 82), (235, 82)], INK, 2)
    a.ellipse((211, 15, 225, 31), INK)
    a.line([(218, 29), (235, 37), (236, 61), (249, 70)], INK, 1)
    for x, y in ((36, 20), (278, 32)):
        a.line([(x, y), (x, y + 15), (x - 7, y + 18)], SAGE, 2)
        a.ellipse((x - 11, y + 14, x, y + 22), SAGE)


@dataclass(frozen=True)
class Story:
    desk: str
    headline: tuple
    fact: str
    source: str
    illustration: object


# Explicit tuple order: no ordering depends on a dictionary, environment, or time.
STORIES = (
    Story(
        "02 / SINGAPORE · ECONOMY",
        ("Mortgage rates", "face more pressure"),
        "Singapore's SORA is rising as markets expect a US Federal Reserve "
        "rate hike this week.",
        "The Straits Times", rates_scene,
    ),
    Story(
        "03 / AUSTRALIA · TECHNOLOGY",
        ("Meta takes down", "750,000 more accounts"),
        "Meta's Australian total reaches 1.5 million as eSafety investigates "
        "compliance with the under-16 ban.",
        "ABC / RNZ", phone_scene,
    ),
    Story(
        "04 / GLOBAL · ENVIRONMENT",
        ("A global treaty", "to protect the soil"),
        "Scientists propose a global soil pact by 2032; no dedicated "
        "international treaty currently protects the resource.",
        "Conversation / RNZ", soil_scene,
    ),
    Story(
        "05 / PACIFIC · HEALTH",
        ("WHO warns against", "HIV travel testing"),
        "WHO urges voluntary, confidential HIV testing after Naoero mandates "
        "tests for travellers arriving from Fiji.",
        "RNZ Pacific", health_scene,
    ),
    Story(
        "06 / CAPE TOWN · RUGBY",
        ("Black Ferns claim", "50th sevens title"),
        "New Zealand beat Australia 41–10 in the Cape Town final, winning "
        "the first two legs of the season.",
        "RNZ Sport", rugby_scene,
    ),
    Story(
        "07 / NEW ZEALAND · CULTURE",
        ("Paul Simon's", "farewell tour dates"),
        "Simon announces his last New Zealand tour: Auckland on 25 March "
        "and Waipara on 27 March 2027.",
        "RNZ Life", music_scene,
    ),
)


def masthead(c):
    c.line([(28, 17), (996, 17)], INK, 2)
    c.text(28, 26, "THE WORLD IN ONE PAGE", 12.5, "bold", MUTED)
    c.text(996, 26, "ISSUE 001 / EARLY MONDAY", 12.5, "bold", MUTED, "rt")
    # Original atlas mark: meridians and parallels inside a globe.
    c.ellipse((30, 53, 81, 104), None, INK, 1.6)
    c.ellipse((43, 53, 68, 104), None, INK, 1)
    c.line([(30, 78.5), (81, 78.5)], INK, 1)
    c.arc((29, 61, 82, 88), 0, 180, INK, 1)
    c.arc((29, 70, 82, 97), 180, 360, INK, 1)
    title = "THE DAILY ATLAS"
    size = 71
    while c.text_width(title, size, "headline") > 893:
        size -= 0.25
    c.text(102, 48, title, size, "headline")
    c.line([(28, 115), (996, 115)], INK, 1.2)
    c.text(28, 128, "A SEVEN-STORY EDITION", 12.5, "bold", MUTED)
    c.text(512, 125, MASTHEAD_DATE, 17, "bold", INK, "mt")
    c.text(996, 128, "WORLD / SCIENCE / LIFE", 12.5, "bold", MUTED, "rt")
    c.line([(28, 153), (996, 153)], INK, 2.4)


def lead(c):
    c.text(28, 171, "01 / ISRAEL · THE LEAD", 13.5, "bold", RED)
    title = ("Coalition deal puts", "Netanyahu on brink")
    for index, line in enumerate(title):
        if c.text_width(line, 44, "headline") > 607:
            raise ValueError("Lead headline exceeds its column")
        c.text(26, 199 + index * 51, line, 44, "headline")
    fact = (
        "Gadi Eisenkot says he has formed a government. A Knesset confidence "
        "vote, expected within days, will decide whether he replaces "
        "Benjamin Netanyahu."
    )
    c.paragraph(28, 314, fact, 606, 18, 24, max_lines=3)
    c.text(28, 401, f"Reuters / RNZ  ·  {DATE}", 14, "bold", MUTED)
    lead_scene(c, (666, 171, 996, 388))
    c.text(831, 401, "Confidence vote still pending", 14, "sans", MUTED, "mt")
    c.line([(28, 429), (996, 429)], INK, 2)
    c.text(28, 441, "SIX MORE STORIES TO KNOW", 12.5, "bold", RED)
    c.text(996, 441, "FACTS, CONTEXT & THE PEOPLE BEHIND THE DAY", 12.5,
           "sans", MUTED, "rt")


def story_card(c, story, x, y):
    width = 308
    c.text(x, y, story.desk, 12.5, "bold", RED)
    story.illustration(c, (x, y + 23, x + width, y + 89))
    for index, line in enumerate(story.headline):
        if c.text_width(line, 23.5, "headline") > width:
            raise ValueError(f"Headline exceeds its column: {line}")
        c.text(x - 0.5, y + 101 + index * 27, line, 23.5, "headline")
    bottom = c.paragraph(x, y + 163, story.fact, width, 16.5, 20, max_lines=4)
    if bottom > y + 243:
        raise ValueError("Story paragraph collides with its source")
    source = f"{story.source} · {DATE}"
    if c.text_width(source, 13.5) > width:
        raise ValueError(f"Source attribution exceeds its column: {source}")
    c.text(x, y + 245, source, 13.5, "sans", MUTED)


def render():
    c = Canvas()
    masthead(c)
    lead(c)
    for index, story in enumerate(STORIES):
        column = index % 3
        row = index // 3
        story_card(c, story, 28 + column * 330, 468 + row * 268)
    # Newspaper column rules, rather than enclosing the stories in UI cards.
    for x in (347, 677):
        c.line([(x, 467), (x, 995)], RULE, 0.65)
    c.line([(28, 728), (996, 728)], RULE, 0.8)
    c.line([(28, 1001), (996, 1001)], INK, 1.3)
    c.text(28, 1008, "Source dates follow local editions: NZDT / SGT.", 11.5,
           "sans", MUTED)
    c.text(996, 1008, "SEVEN STORIES. ONE GLANCE.", 11.5, "bold", MUTED, "rt")
    return c.image.resize((WIDTH, HEIGHT), Image.Resampling.LANCZOS)


def main():
    image = render()
    png = BytesIO()
    image.save(png, format="PNG", optimize=True, compress_level=9)
    data = png.getvalue()
    if image.size != (1024, 1024) or len(data) >= 1048576:
        raise RuntimeError("PNG exceeds competition dimensions or byte limit")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    destination = Path(output_dir) / "entry.png" if output_dir else Path(__file__).resolve().with_name("entry.png")
    destination.write_bytes(data)
    destination.chmod(0o644)
    print(f"entry.png: {image.width}x{image.height}, {len(data)} bytes")
    print(f"sha256: {sha256(data).hexdigest()}")


if __name__ == "__main__":
    main()
