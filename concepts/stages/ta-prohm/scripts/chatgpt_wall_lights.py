"""The Tunnels' wall lights, seen straight from the front, cut from ../chatgpt/chatgpt-wall-lights.png
(ChatGPT's, cleaned by Pixelize onto its own pixels): a shelf of candles, a niche with an oil lamp, one
with candles, and the shelf burned out. The picture is twice the road's size, so its pieces are halved
as the breakables are, their lines and outline kept. `python3 chatgpt_wall_lights.py`.
"""
from collections import Counter

from chatgpt_props import columns_of, halved, lightness, outlined
from chatgpt_tiles import OUT, open_picture, without_magenta

PIECES = ['candle-shelf', 'niche-lamp', 'niche-candles', 'candle-shelf-out']

EMBER, CORE = (205, 70, 33), (249, 216, 134)
CLAY = (113, 81, 48)
# the picture's embers are a deep red, which at the road's size reads as blood and not as fire
FIRE = (236, 126, 44)
# its brown stones take the grey-green of the Tunnels' wall; its wax is lighter than any stone
WAX_FROM = 165


def graded(*colour):
    if colour == EMBER:
        return FIRE

    red, green, blue = without_magenta(*colour)
    is_stone = red >= green and red < WAX_FROM and colour != CLAY

    return (round(red * 0.88), round(green * 0.99), min(255, round(blue * 1.12))) if is_stone else (red, green, blue)


def flames_of(piece):
    reach = range(-1, 2)
    pixels = {(x, y): piece.getpixel((x, y))[:3] for y in range(piece.height) for x in range(piece.width)}
    fire = {spot for spot, colour in pixels.items() if colour == FIRE}
    core = {
        (x, y)
        for (x, y), colour in pixels.items()
        if colour == CORE and any((x + i, y + j) in fire for i in reach for j in reach)
    }

    return {spot: pixels[spot] for spot in fire | core}


# a flame is two or three pixels wide on the road, all of it edge, so the outline would put it out
def relit(small, piece):
    blocks = {}
    for (x, y), colour in flames_of(piece).items():
        blocks.setdefault((x // 2, y // 2), []).append(colour)

    out = small.copy()
    for spot, colours in blocks.items():
        if len(colours) > 1:
            out.putpixel(spot, (*Counter(colours).most_common(1)[0][0], 255))

    return out


def main():
    picture = open_picture('chatgpt-wall-lights', graded, scale=1)
    pieces = [picture.crop((left, 0, right, picture.height)) for left, right in columns_of(picture)]
    if len(pieces) != len(PIECES):
        raise SystemExit(f'found {len(pieces)} pieces, not {len(PIECES)}')

    outline = min((colour for colour in picture.get_flattened_data() if colour[3]), key=lightness)
    for name, cut in zip(PIECES, pieces):
        piece = cut.crop(cut.getbbox())
        small = relit(outlined(halved(piece), outline), piece)
        small.save(OUT / f'dress/{name}.png')
        print(name, small.size)


if __name__ == '__main__':
    main()
