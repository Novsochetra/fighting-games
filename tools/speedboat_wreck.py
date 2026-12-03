"""Build the raiders' engine boat sunk, from the sailing one itself.

called by `tonle_sap_sprites.py` with the folder of the lake sprites it has just built: reads
`../boats/speedboat.png` and the deck fire's `fire.png`, and writes `../boats/speedboat-wreck.png`,
the same boat in the same frame, so the game swaps one for the other where the boat lies without the
boat changing. Two paintings of a wreck came out as other boats.
"""
import math
from PIL import Image

from tonle_sap_sprites import save, scaled, trimmed

# the sunk engine boat: how dark each burnt patch goes, its two holes ([middle], [half size]) in
# the hull's side, the flag's box, and where the engine's cage top burns
WRECK_BURNS = [1, 0.42, 1, 0.62, 0.48, 1, 0.7]
WRECK_HOLES = [((62, 47), (5, 3)), ((98, 45), (4, 2))]
WRECK_HOLE, WRECK_EMBER = (22, 14, 14, 255), (196, 92, 34, 255)
WRECK_FLAG = (17, 1, 39, 17)
WRECK_ENGINE = (31, 23)


def charred(boat):
    out = boat.copy()
    for x in range(boat.width):
        for y in range(boat.height):
            red, green, blue, alpha = boat.getpixel((x, y))
            burn = WRECK_BURNS[((x // 4) * 7 + (y // 3) * 11) % len(WRECK_BURNS)]
            if alpha and burn < 1:
                out.putpixel((x, y), (round(red * burn), round(green * burn), round(blue * burn), alpha))

    return out


def holed(boat):
    out = boat.copy()
    for (centre_x, centre_y), (half_w, half_h) in WRECK_HOLES:
        for x in range(centre_x - half_w - 1, centre_x + half_w + 2):
            for y in range(centre_y - half_h - 1, centre_y + half_h + 2):
                reach = ((x - centre_x) / (half_w + 0.5)) ** 2 + ((y - centre_y) / (half_h + 0.5)) ** 2
                # a hole knocked through planks is ragged, its edge glowing only here and there
                edge = 1 + 0.45 * math.sin(math.atan2(y - centre_y, x - centre_x) * 3 + centre_x)
                if not boat.getpixel((x, y))[3] or reach > edge + 0.6:
                    continue

                if reach <= edge:
                    out.putpixel((x, y), WRECK_HOLE)
                elif (x * 3 + y) % 4 == 0:
                    out.putpixel((x, y), WRECK_EMBER)

    return out


def torn_flag(boat):
    # the flag's fly end burnt away, ragged, its hoist still on the pole
    out = boat.copy()
    left, top, right, bottom = WRECK_FLAG
    for x in range(left, right):
        for y in range(top, bottom):
            red, green, blue, alpha = boat.getpixel((x, y))
            if alpha and red + green + blue < 150 and x >= left + 9 + (y * 5) % 7:
                out.putpixel((x, y), (0, 0, 0, 0))

    return out


def build_wreck(lake):
    # the raiders' own engine boat burnt, holed and its flag torn, in its own frame, so the game
    # swaps one for the other where the boat lies without the boat changing
    boat = Image.open(lake.parent / 'boats' / 'speedboat.png').convert('RGBA')
    wreck = torn_flag(holed(charred(boat)))
    fire = Image.open(lake / 'fire.png').convert('RGBA').crop((0, 0, 30, 32))
    flame = scaled(trimmed(fire), 0.6)
    engine_x, engine_top = WRECK_ENGINE
    wreck.alpha_composite(flame, (engine_x - flame.width // 2, engine_top - flame.height))
    save(wreck, lake.parent / 'boats' / 'speedboat-wreck.png', 28, 6, 0)
