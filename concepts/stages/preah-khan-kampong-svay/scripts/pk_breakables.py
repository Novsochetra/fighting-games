"""What breaks on the road to Preah Khan, one pixel to a world pixel, cut from the Krea paintings on
their own pixels: the jar, the roped crate and the palm-sugar tub, each whole and broken (pk-breakables.png), the
rice sacks, drawn by hand (`pk_breakables_sacks.py`), then more jars, as fifteen stand on the road
(`pk_breakables_pots.py`), the crate the rations come in, whole and broken (`pk_breakables_crate.py`), what else is
packed (`pk_breakables_goods.py`), and each pot's own shards (`pk_breakables_shards.py`), of which those of the two ewers are the
moat's now (`pk_moat_painted_shards.py`). The clay is duller than
painted: it was the hottest thing on every screen. The rope bridge's planks are `pk_shared_bridge.py`'s.

    ~/flux3-env/bin/python pk_breakables.py
"""
from PIL import Image

from pk_breakables_crate import broken_crate, crate, of_wood, roped_crate
from pk_breakables_goods import goods
from pk_breakables_pots import ewer, krama_pot, lidded_jar, pot_pair, pots, sugar_pot
from pk_breakables_sacks import sack, torn_sack
from pk_breakables_shards import shattered
from pk_breakables_tiles import broken_tiles
from pk_breakables_ware import BOUNCE
from pk_props_lib import (CLEAR, GAME, beside_hero, cut, folded, halved, ink, lightness, outlined, ramped, trimmed)

OUT = GAME / 'assets/sprites/lake'
FRAME = (48, 30)
CRATES, JARS = 'pk-breakables-crates-r2', 'pk-breakables-jars-r2'
CLAY = ('241816', '3e241d', '5a3024', '743d2a', '8c4e33', 'a5653f', 'bd8152', 'd2a06c')
# the painter's navy hoops and lines, to the dusk of this road
DUSK = ('141b1e', '1c2c31', '263c41')


def halved_piece(name, box):
    return outlined(halved(cut(name, box)))


def is_clay(hue, saturation):
    """The jar's own reds, its orange light with them; the straw of a lid and the teal rim are not."""
    return saturation > 0.35 and (hue < 0.085 or hue > 0.95)


def thin_bounce(jar):
    """The painter's teal shade is warm on this dry road, the darker at the very edge."""
    out = jar.copy()
    for y in range(jar.height):
        row = [x for x in range(jar.width) if jar.getpixel((x, y))[3]]
        for place, x in enumerate(row):
            red, green, blue, _ = jar.getpixel((x, y))
            if lightness((red, green, blue)) > 30 and blue > red:
                out.putpixel((x, y), ink(CLAY[1]) if place > 1 else BOUNCE)

    return out


def framed(pieces, size):
    width, height = size
    sheet = Image.new('RGBA', (width * len(pieces), height), CLEAR)
    for i, piece in enumerate(pieces):
        if piece.width > width or piece.height > height:
            raise SystemExit(f'piece {i} of {piece.size} does not fit a frame of {size}')
        sheet.alpha_composite(piece, (i * width + (width - piece.width) // 2, height - piece.height))

    return sheet


def breakables():
    jar = thin_bounce(ramped(halved_piece(JARS, (0, 0, 70, 70)), CLAY, is_clay))

    slats, tub, staves = (of_wood(halved_piece(CRATES, box)) for box in ((0, 60, 78, 96), (85, 0, 171, 55), (80, 62, 171, 96)))

    return [jar, shattered(jar), roped_crate(), slats, tub, staves,
            sack(), torn_sack(), lidded_jar(), pot_pair(), *pots(), crate(), broken_crate(slats), *goods(slats),
            *map(shattered, (lidded_jar(), ewer(), sugar_pot(), krama_pot())), broken_tiles(), shattered(ewer())]


def in_dusk(sheet):
    return ramped(sheet, DUSK, lambda hue, saturation: 0.6 < hue < 0.9 and saturation > 0.25)


def frames_in(sheet, count):
    width = sheet.width // count

    return [trimmed(sheet.crop((i * width, 0, (i + 1) * width, sheet.height))) for i in range(count)]


def main():
    jars = in_dusk(folded(framed(breakables(), FRAME), 112))
    jars.save(OUT / 'pk-breakables.png', optimize=True)
    print('pk-breakables', jars.size)
    beside_hero(frames_in(jars, len(breakables())), 'breakables.png', 6)


if __name__ == '__main__':
    main()
