# the rides' lanterns lit: the cable car's inside the cloud, its glass warm and a stepped, dithered
# amber halo round it at two strengths (the ride swaps them in as it enters the white-out and out
# again as it leaves it); and the goods lift's, its halo on the shaft wall round it and a pool of
# its light on the deck under it
import sys
from pathlib import Path

from PIL import Image

GAME = Path(sys.argv[1]) if len(sys.argv) > 1 else Path('apps/web/games/steel-and-dust/assets/backdrops/bokor')
LANTERN = (751, 29)
LIFT_LANTERN = (101, 30)
LIFT_MARGIN = 24
AMBER = (255, 176, 88)
GLASS = (255, 214, 140)
BAYER = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]
RINGS = {'weak': [(5, 0.42), (9, 0.26), (14, 0.14), (19, 0.06)],
         'strong': [(7, 0.82), (12, 0.56), (18, 0.34), (26, 0.16)]}


def pad(image, margin):
    out = Image.new('RGBA', (image.width + margin * 2, image.height), (0, 0, 0, 0))
    out.alpha_composite(image, (margin, 0))

    return out


def ring_alpha(rings, distance, x, y):
    # each ring's edge is dithered into the next, so the halo steps the way the stage's light does
    for index, (radius, alpha) in enumerate(rings):
        if distance < radius - 1.5:
            return alpha

        if distance < radius + 1.5:
            outer = rings[index + 1][1] if index + 1 < len(rings) else 0
            share = (distance - radius + 1.5) / 3
            return outer if BAYER[y % 4][x % 4] / 16 < share else alpha

    return 0


def halo(size, rings, lantern=LANTERN):
    layer = Image.new('RGBA', size, (0, 0, 0, 0))
    pixels = layer.load()
    cx, cy = lantern
    reach = rings[-1][0] + 2
    for y in range(max(0, cy - reach), min(size[1], cy + reach)):
        for x in range(cx - reach, cx + reach):
            distance = ((x - cx) ** 2 + (y - cy) ** 2) ** 0.5
            alpha = ring_alpha(rings, distance, x, y)
            if alpha:
                pixels[x, y] = (*AMBER, round(alpha * 255))

    return layer


def warm(car, rings, lantern=LANTERN):
    out = car.copy()
    pixels = out.load()
    cx, cy = lantern
    for y in range(cy - 9, cy + 9):
        for x in range(cx - 6, cx + 7):
            red, green, blue, alpha = pixels[x, y]
            if alpha > 200 and red + green + blue > 520:
                pixels[x, y] = (*GLASS, alpha)

    reach = rings[1][0]
    for y in range(max(0, cy - reach), cy + reach):
        for x in range(cx - reach, cx + reach):
            red, green, blue, alpha = pixels[x, y]
            if alpha and (x - cx) ** 2 + (y - cy) ** 2 < reach**2:
                pixels[x, y] = (min(255, red + 26), min(255, green + 12), blue, alpha)

    return out


def deck_pool(image, lantern, deck_row):
    pixels = image.load()
    cx = lantern[0]
    for y in range(deck_row - 2, deck_row + 4):
        for x in range(cx - 40, min(image.width, cx + 12)):
            red, green, blue, alpha = pixels[x, y]
            share = max(0.0, 1 - abs(x - cx + 10) / 34) * (0.55 if y < deck_row else 0.35)
            if alpha > 200 and share > BAYER[y % 4][x % 4] / 40:
                pixels[x, y] = (min(255, red + round(70 * share)), min(255, green + round(40 * share)), blue, alpha)


def lift():
    car = pad(Image.open(GAME / 'goods-lift.png').convert('RGBA'), LIFT_MARGIN)
    lantern = (LIFT_LANTERN[0] + LIFT_MARGIN, LIFT_LANTERN[1])
    rings = [(6, 0.5), (11, 0.3), (18, 0.16), (26, 0.07)]
    out = halo(car.size, rings, lantern)
    lit = warm(car, rings, lantern)
    deck_pool(lit, lantern, 66)
    out.alpha_composite(lit)

    out.save(GAME / 'goods-lift-glow.png')
    print('goods-lift-glow', out.size)


def main():
    # in the white-out no rock hides the cable on past the car, so its strong frame there keeps
    # the far half (`-through`, from cable-car.png); the others end it at the car
    sources = (('cable-car-arrived', '', RINGS), ('cable-car', '-through', {'strong': RINGS['strong']}))
    for source, suffix, strengths in sources:
        car = Image.open(GAME / f'{source}.png').convert('RGBA')
        for name, rings in strengths.items():
            out = halo(car.size, rings)
            out.alpha_composite(warm(car, rings))
            out.save(GAME / f'cable-car-glow-{name}{suffix}.png')
            print(name + suffix, out.size)

    lift()


if __name__ == '__main__':
    main()
