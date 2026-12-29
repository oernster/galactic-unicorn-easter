# A bunny hiding painted eggs in a spring meadow, chicks hatching
# from them, butterflies and a scrolling Happy Easter message
# for the Pimoroni Galactic Unicorn (53 x 11 LEDs), MicroPython.
# Brightness: the LUX + and LUX - buttons on the back.

import math
import random
import time

from galactic import GalacticUnicorn
from picographics import DISPLAY_GALACTIC_UNICORN, PicoGraphics

gu = GalacticUnicorn()
graphics = PicoGraphics(display=DISPLAY_GALACTIC_UNICORN)
WIDTH = GalacticUnicorn.WIDTH
HEIGHT = GalacticUnicorn.HEIGHT

# ---- Timing (one frame is FRAME_MS milliseconds) ----
FRAME_MS = 50
HOP_FRAMES = 12             # frames the bunny is in the air for
REST_FRAMES = 9             # frames it sits between hops
GROW_FRAMES = 8             # frames between flower growth steps
HATCH_FRAMES = 260          # frames of hatching and dancing
HATCH_GAP_FRAMES = 18       # frames between one egg hatching and the next
WOBBLE_FRAMES = 26          # frames an egg wobbles before it cracks
WOBBLE_STEP_FRAMES = 3      # frames per wobble from side to side
CRACK_FRAMES = 12           # frames it stays cracked before the chick appears
BOUNCE_FRAMES = 6           # frames per chick bounce, up or down
FLAP_FRAMES = 3             # frames per butterfly wing beat
CLOUD_STEP_FRAMES = 12      # frames per one-pixel cloud move
RAY_FRAMES = 10             # frames between sunbeam changes
PETAL_STEP_FRAMES = 4       # frames per petal fall step
TEXT_STEP_FRAMES = 1        # frames per one-pixel message move
TEXT_SHIMMER_FRAMES = 8     # frames between letter colour changes

# ---- Look ----
MESSAGE = "HAPPY EASTER!"
LETTER_GAP = 1              # blank columns between letters
PETALS = 14
START_BRIGHTNESS = 0.5
BRIGHTNESS_STEP = 0.01

# ---- Movement ----
HOP_LENGTH = 10             # pixels; also the space from one egg to the next
HOP_HEIGHT = 2              # pixels
FLUTTER_HEIGHT = 1.4        # pixels a butterfly rises and falls by
FLUTTER_TURN = 0.17         # how quickly it does so, in radians per frame
BUTTERFLY_SPEED = 0.3       # pixels per frame

# One character per LED; "." is transparent.
COLOURS = {
    "W": (185, 175, 190),   # bunny
    "T": (255, 255, 255),   # bunny tail
    "P": (255, 70, 120),    # ears and nose
    "K": (20, 0, 40),       # eyes; cracks
    "g": (0, 95, 10),       # stems
    "o": (255, 195, 0),     # flower centres
    "y": (255, 190, 0),     # chick
    "b": (255, 70, 0),      # beak
    "S": (255, 170, 0),     # sun
    "R": (120, 65, 0),      # sunbeams
    "C": (45, 50, 75),      # cloud
}
GRASS_RGBS = [(0, 75, 5), (15, 105, 0)]   # blades take these in turn
FLOWER_RGBS = [(255, 40, 110), (150, 50, 255), (255, 255, 255)]
BUTTERFLY_RGBS = [(0, 140, 255), (255, 80, 200)]
PETAL_RGBS = [(110, 30, 55), (90, 70, 85), (60, 25, 90)]
TEXT_RGBS = [(255, 90, 150), (255, 200, 40), (60, 220, 110), (90, 160, 255),
             (190, 100, 255)]
# Each egg: its shell, then its painted band.
EGG_RGBS = [
    ((255, 50, 120), (255, 220, 60)),
    ((0, 130, 255), (255, 255, 255)),
    ((150, 50, 255), (80, 240, 130)),
    ((0, 190, 90), (255, 90, 170)),
    ((255, 100, 0), (0, 190, 255)),
]

BUNNY_SITTING = [
    "...W.W..",
    "...P.P..",
    "...WWWW.",
    "...WWKWP",
    ".WWWWWW.",
    "TWWWWW..",
    ".WWWWWW.",
    ".WW..WW.",
]
BUNNY_HOPPING = [
    "..W.W...",
    "...P.P..",
    "...WWWW.",
    "...WWKWP",
    ".WWWWWW.",
    "TWWWWWWW",
    ".WWWWW.W",
    "WW......",
]
# "a" is the shell and "z" the band, in each egg's own colours.
EGG = [
    ".a.",
    "aaa",
    "zzz",
    "aaa",
]
EGG_CRACKED = [
    ".a.",
    "aKa",
    "KzK",
    "aaa",
]
SHELL = [
    "z.z",
    "aaa",
]
CHICK = [
    ".yy.",
    ".yKb",
    "yyy.",
]
# "f" is the flower's own colour.
FLOWER = [
    ".f.",
    "fof",
    ".f.",
    ".g.",
    "gg.",
]
SUN = [
    "RSSS",
    ".SSS",
    "..SS",
    "R..R",
]
SUN_TURNED = [
    ".SSS",
    "RSSS",
    "..SS",
    ".R..",
]
CLOUD = [
    "..CCC...",
    ".CCCCCC.",
    "CCCCCCCC",
]
BUTTERFLY_FRAMES = [["f.f", "fff", "f.f"], [".f.", ".f.", ".f."]]

# 7-row font with just the letters the message needs; "#" is lit.
FONT = {
    "H": ["#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "A": [".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "P": ["####.", "#...#", "#...#", "####.", "#....", "#....", "#...."],
    "Y": ["#...#", "#...#", ".#.#.", "..#..", "..#..", "..#..", "..#.."],
    "E": ["#####", "#....", "#....", "####.", "#....", "#....", "#####"],
    "S": [".####", "#....", "#....", ".###.", "....#", "....#", "####."],
    "T": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."],
    "R": ["####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"],
    "!": ["#", "#", "#", "#", "#", ".", "#"],
    " ": ["..", "..", "..", "..", "..", "..", ".."],
}
FONT_H = len(FONT["H"])

# ---- Layout ----
GROUND_Y = HEIGHT - 1
FIRST_EGG_X = 5
EGG_XS = [FIRST_EGG_X + HOP_LENGTH * n for n in range(len(EGG_RGBS))]
EGG_Y = GROUND_Y - len(EGG)
SHELL_Y = GROUND_Y - len(SHELL)
CHICK_Y = SHELL_Y - len(CHICK) + 1      # sitting in the shell
FLOWER_XS = [x - HOP_LENGTH // 2 for x in EGG_XS] + [EGG_XS[-1] + HOP_LENGTH // 2]
BUNNY_W = len(BUNNY_SITTING[0])
BUNNY_Y = GROUND_Y - len(BUNNY_SITTING)
BUNNY_OVER_EGG = 2          # columns the bunny's tail lands behind an egg
BUNNY_START_X = FIRST_EGG_X - BUNNY_OVER_EGG - 2 * HOP_LENGTH
SUN_X = WIDTH - len(SUN[0])
CLOUD_W = len(CLOUD[0])
CLOUD_START_X = 6
BUTTERFLY_W = len(BUTTERFLY_FRAMES[0][0])
BUTTERFLY_Y = 1.5
TEXT_Y = (GROUND_Y - FONT_H + 1) // 2   # centred in the sky


def pen(rgb):
    return graphics.create_pen(*rgb)


# Every pen is made once, here, so that no frame has to make one.
PENS = {ch: pen(rgb) for ch, rgb in COLOURS.items()}
BLACK = pen((0, 0, 0))
GRASS_PENS = [pen(rgb) for rgb in GRASS_RGBS]
PETAL_PENS = [pen(rgb) for rgb in PETAL_RGBS]
TEXT_PENS = [pen(rgb) for rgb in TEXT_RGBS]


def pens_with(**extra):
    """The usual pens, plus some letters that mean a colour of their own."""
    pens = dict(PENS)
    for ch, rgb in extra.items():
        pens[ch] = pen(rgb)
    return pens


EGG_PENS = [pens_with(a=shell, z=band) for shell, band in EGG_RGBS]
FLOWER_PENS = [pens_with(f=rgb) for rgb in FLOWER_RGBS]
BUTTERFLY_PENS = [pens_with(f=rgb) for rgb in BUTTERFLY_RGBS]


def build_text(text):
    """Lit pixels of some text as (x, y, letter number), plus its width."""
    pixels = []
    x = 0
    for number, letter in enumerate(text):
        glyph = FONT[letter]
        for dy, row in enumerate(glyph):
            for dx, ch in enumerate(row):
                if ch == "#":
                    pixels.append((x + dx, dy, number))
        x += len(glyph[0]) + LETTER_GAP
    return pixels, x - LETTER_GAP


MESSAGE_PIXELS, MESSAGE_W = build_text(MESSAGE)


def dot(x, y):
    """Light one LED in the current pen; anything off the display is skipped."""
    px = round(x)
    py = round(y)
    if 0 <= px < WIDTH and 0 <= py < HEIGHT:
        graphics.pixel(px, py)


def draw_sprite(rows, x, y, pens=PENS):
    for dy, row in enumerate(rows):
        for dx, ch in enumerate(row):
            if ch in pens:
                graphics.set_pen(pens[ch])
                dot(x + dx, y + dy)


def clear_sky():
    graphics.set_pen(BLACK)
    graphics.clear()


def draw_grass():
    for x in range(WIDTH):
        graphics.set_pen(GRASS_PENS[x % len(GRASS_PENS)])
        dot(x, GROUND_Y)


def draw_meadow(clock, grown):
    """Sun, cloud, grass and flowers; grown is how many flower rows are up."""
    sun = SUN if (clock // RAY_FRAMES) % 2 == 0 else SUN_TURNED
    draw_sprite(sun, SUN_X, 0)
    span = WIDTH + CLOUD_W
    cloud_x = (CLOUD_START_X + CLOUD_W + clock // CLOUD_STEP_FRAMES) % span - CLOUD_W
    draw_sprite(CLOUD, cloud_x, 0)
    for number, x in enumerate(FLOWER_XS):
        draw_sprite(FLOWER[:grown], x, GROUND_Y - grown,
                    FLOWER_PENS[number % len(FLOWER_PENS)])
    draw_grass()


def check_buttons():
    if gu.is_pressed(GalacticUnicorn.SWITCH_BRIGHTNESS_UP):
        gu.adjust_brightness(BRIGHTNESS_STEP)
    if gu.is_pressed(GalacticUnicorn.SWITCH_BRIGHTNESS_DOWN):
        gu.adjust_brightness(-BRIGHTNESS_STEP)


def show(started):
    """Put the finished frame on the LEDs; wait out the rest of its time."""
    check_buttons()
    gu.update(graphics)
    spent = time.ticks_diff(time.ticks_ms(), started)
    time.sleep_ms(max(0, FRAME_MS - spent))


def bunny_at(frame):
    """Where the bunny is: its x, then how far off the ground it is."""
    hops, step = divmod(frame, HOP_FRAMES + REST_FRAMES)
    share = min(step / HOP_FRAMES, 1)
    x = BUNNY_START_X + round((hops + share) * HOP_LENGTH)
    lift = round(HOP_HEIGHT * 4 * share * (1 - share))
    return x, lift


def hide_eggs():
    """The bunny hops across, leaving an egg wherever it lands."""
    frame = 0
    x, lift = bunny_at(frame)
    while x < WIDTH:
        started = time.ticks_ms()
        clear_sky()
        draw_meadow(frame, min(frame // GROW_FRAMES, len(FLOWER)))
        for egg_x, pens in zip(EGG_XS, EGG_PENS):
            if x > egg_x - BUNNY_OVER_EGG:
                draw_sprite(EGG, egg_x, EGG_Y, pens)
        draw_sprite(BUNNY_HOPPING if lift else BUNNY_SITTING, x, BUNNY_Y - lift)
        show(started)
        frame += 1
        x, lift = bunny_at(frame)
    return frame


def draw_egg(number, age):
    """One egg, so many frames after its turn to hatch came round."""
    x = EGG_XS[number]
    pens = EGG_PENS[number]
    if age < 0:
        draw_sprite(EGG, x, EGG_Y, pens)
    elif age < WOBBLE_FRAMES:
        draw_sprite(EGG, x + (age // WOBBLE_STEP_FRAMES) % 2, EGG_Y, pens)
    elif age < WOBBLE_FRAMES + CRACK_FRAMES:
        draw_sprite(EGG_CRACKED, x, EGG_Y, pens)
    else:
        bounce = (age // BOUNCE_FRAMES) % 2
        draw_sprite(CHICK, x, CHICK_Y - bounce)
        draw_sprite(SHELL, x, SHELL_Y, pens)


def draw_butterflies(frame):
    wings = BUTTERFLY_FRAMES[(frame // FLAP_FRAMES) % len(BUTTERFLY_FRAMES)]
    flown = frame * BUTTERFLY_SPEED - BUTTERFLY_W
    flutter = FLUTTER_HEIGHT * math.sin(frame * FLUTTER_TURN)
    right, left = BUTTERFLY_PENS
    draw_sprite(wings, flown, BUTTERFLY_Y + flutter, right)
    draw_sprite(wings, WIDTH - BUTTERFLY_W - flown, BUTTERFLY_Y - flutter, left)


def hatch(clock):
    """The eggs wobble, crack and hatch in turn; the chicks bounce."""
    for frame in range(HATCH_FRAMES):
        started = time.ticks_ms()
        clear_sky()
        draw_meadow(clock + frame, len(FLOWER))
        for number in range(len(EGG_XS)):
            draw_egg(number, frame - number * HATCH_GAP_FRAMES)
        draw_butterflies(frame)
        show(started)


def new_petal(y):
    return [random.randrange(WIDTH), y, random.choice(PETAL_PENS)]


def message():
    """The message scrolls right to left through falling blossom."""
    petals = [new_petal(random.randrange(GROUND_Y)) for _ in range(PETALS)]
    text_x = WIDTH
    frame = 0
    while text_x >= -MESSAGE_W:
        started = time.ticks_ms()
        clear_sky()
        if frame % PETAL_STEP_FRAMES == 0:
            for number, (x, y, petal_pen) in enumerate(petals):
                if y + 1 >= GROUND_Y:
                    petals[number] = new_petal(0)
                else:
                    x = (x + random.choice((-1, 0, 1))) % WIDTH
                    petals[number] = [x, y + 1, petal_pen]
        for x, y, petal_pen in petals:
            graphics.set_pen(petal_pen)
            dot(x, y)
        draw_grass()
        shimmer = frame // TEXT_SHIMMER_FRAMES
        for dx, dy, number in MESSAGE_PIXELS:
            if 0 <= text_x + dx < WIDTH:
                graphics.set_pen(TEXT_PENS[(number + shimmer) % len(TEXT_PENS)])
                dot(text_x + dx, TEXT_Y + dy)
        show(started)
        frame += 1
        if frame % TEXT_STEP_FRAMES == 0:
            text_x -= 1


def main():
    gu.set_brightness(START_BRIGHTNESS)
    while True:
        hatch(hide_eggs())
        message()


main()
