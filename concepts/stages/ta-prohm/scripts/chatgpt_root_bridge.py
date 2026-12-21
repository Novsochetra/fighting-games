"""The Gallery Roof's root bridge, cut from ../chatgpt/chatgpt-root-bridge.png (ChatGPT's, made to the
game's size by `pixelize --width 98 --colours 48`). It fills its gap and no more: its two ends are
joined at a crossing of the roots, and each spreads flat against its own bank's stones. The left bank
is as high as the bridge, so nothing of that end stands over the road.
`python3 chatgpt_root_bridge.py`.
"""
from PIL import Image

from chatgpt_props import lightness
from chatgpt_tiles import CLEAR, OUT, open_picture

GAP = 64
LEFT = 32
WALK_ROW = 7


# where the background shows through a thin rootlet its colour is a purple
def graded(red, green, blue):
    if blue > green:
        red, blue = min(red, green + 34), green

    return round(red * 0.95), round(green * 0.95), blue


def joined(bridge, outline):
    out = Image.new('RGBA', (GAP, bridge.height), CLEAR)
    out.paste(bridge.crop((0, 0, LEFT, bridge.height)), (0, 0))
    out.paste(bridge.crop((bridge.width - (GAP - LEFT), 0, bridge.width, bridge.height)), (LEFT, 0))
    out.paste(CLEAR, (0, 0, LEFT, WALK_ROW))

    for x in range(LEFT):
        if out.getpixel((x, WALK_ROW))[3]:
            out.putpixel((x, WALK_ROW), outline)

    return out


def without_specks(piece):
    out = piece.copy()
    solid = lambda x, y: 0 <= x < piece.width and 0 <= y < piece.height and piece.getpixel((x, y))[3]
    for y in range(piece.height):
        for x in range(piece.width):
            if not any(solid(x + i, y + j) for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                out.putpixel((x, y), CLEAR)

    return out


def main():
    picture = open_picture('chatgpt-root-bridge', graded, scale=1)
    outline = min((colour for colour in picture.get_flattened_data() if colour[3]), key=lightness)
    bridge = without_specks(joined(picture.crop(picture.getbbox()), outline))
    bridge.save(OUT / 'root-bridge.png')
    print('root-bridge', bridge.size)


if __name__ == '__main__':
    main()
