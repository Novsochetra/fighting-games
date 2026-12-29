"""The diggers' lantern on a long rope from the cave's roof, its flame in four frames, and the cave's
farther terraces gone a step paler, so that the road stands clear before them."""
from PIL import Image

from pb_art import BACKDROPS, save, trimmed
from pb_fit import folded, toward
from pb_layers_cave_kit import read
from pb_zone_shrine_wood import WOOD

LANTERN = (38, 16, 59, 45)
ROPE = 52
MINT = (0xb4, 0xdc, 0xca)


def lamp(frame):
    piece = Image.open(BACKDROPS / f'dress/dp-prop-lantern-80-{frame}.png').convert('RGBA').crop(LANTERN)
    out = Image.new('RGBA', (piece.width, ROPE + piece.height))
    middle = piece.width // 2
    for row in range(ROPE + 2):
        for i, ink in enumerate(('rope', 'rope-deep') if row % 3 else ('rope-deep', 'rope')):
            out.putpixel((middle + i, row), tuple(int(value) for value in WOOD[ink]))

    out.alpha_composite(piece, (0, ROPE))

    return out


def barrels():
    """The diggers' water barrels, their wood a step down into the lamp light."""
    whole = read('camp-things', 443, keyed=True, colours=48)
    stack = trimmed(whole.crop((54, 145, 120, 215)))

    return folded(toward(stack, (0x5a, 0x40, 0x2c), 0.24), 16)


def nearer():
    picture = Image.open(BACKDROPS / 'shrine-near.png').convert('RGBA')

    return folded(toward(picture, MINT, 0.34), 40)


if __name__ == '__main__':
    for frame in range(4):
        save(lamp(frame), f'dress/zs-lamp-{frame}.png')

    save(barrels(), 'dress/zs-barrels.png')
    save(nearer(), 'shrine-falls.png')
