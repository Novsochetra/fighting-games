"""The breakables, whole and broken, on two sheets in the frames the game keeps them in: 48 x 30,
standing on the last row, in the order of the engine's kinds (jar, crate, basket, sack or barrel)."""
from bm_props_bits import beam, heap, shards, straw, torn, wet
from bm_props_jars import glazed_jar
from bm_props_matter import blank, drawn, lay, put
from bm_props_parts import crate, glazed, jar, knot, roped, shaded
from bm_props_sacks import lying_sack, tied_sack
from bm_props_wood import bamboo, upright

FRAME = (48, 30)
JAR = [5.5, 6.5, 6, 5, 5, 6.5, 8.2, 9.2, 9.8, 10, 10, 10, 9.8, 9.5, 9.1, 8.7, 8.2, 7.7, 7.2, 6.7, 6.3, 6, 6, 6]
SMALL_POT = [2.6, 3.4, 2.6, 3.4, 4.4, 5, 5, 5, 4.7, 4.2, 3.6]
POT = [4, 5, 4, 5.5, 7, 7.8, 8, 7.8, 7.2, 6.2, 5.4]


def framed(*parts):
    """(drawing, its left edge from the frame's middle) standing on the frame's last row."""
    out = blank(*FRAME)
    for part, x in parts:
        lay(out, part, FRAME[0] // 2 + x, FRAME[1] - part.height)

    return out


# a wooden cover with a knob, straw sticking out under it
COVER = ('.....kkk.....', '..kkkhookkk..', '.khhhhooooomk', 'khhooooooommk', '.ksrsrrsrsrk.')
COVER_INKS = dict(k=('new_timber', 0.0), h=('new_timber', 0.9), o=('new_timber', 0.68), m=('new_timber', 0.42), s=('straw', 0.9), r=('straw', 0.55))


def water_jar(seed=3):
    pot = glazed_jar(JAR, seed, 'iron', 10, ((-0.6, 3), (-0.1, 5), (0.4, 2.4), (0.8, 4)), 0.56, rings=(6,))
    out = lay(blank(pot.width, pot.height + 3), pot, 0, 3)

    return lay(out, drawn(COVER, COVER_INKS), pot.width // 2 - 6, 0)


def water_jar_broken():
    out = blank(*FRAME)
    lay(out, wet(40, 4), 5, 28)
    lay(out, torn(water_jar(), 17, 6, 5), 13, FRAME[1] - 27)

    return shards(out, ((1, 1), (3, 34), (0, 36), (2, 9)), 28, ('iron', 'clay'))


def camp_crate():
    out = crate(30, 26, 7)

    return knot(roped(out, 14, 0, 26), 13, 9)


CHISEL = ('kkkkkkkkkkkkk.', 'khhhhhhmkoobok', 'kkkkkkkkkkkkkk')
FINIAL = ('...k...', '..klk..', '..ksk..', '.klsdk.', '.klsdk.', 'klsssdk', 'klssddk', 'kksssdk', '.kkkkk.', '.klsdk.', 'kllssdk',
          'kkkkkkk')
TOOL_INKS = dict(k=('iron', 0), h=('iron', 0.95), m=('iron', 0.6), o=('new_timber', 0.7), b=('new_timber', 0.4),
                 l=('stone', 0.9), s=('stone', 0.62), d=('stone', 0.36))


def camp_crate_broken():
    """Its boards sprung, the finial it was to carry off standing in its straw, a chisel beside it."""
    out = blank(*FRAME)
    low = torn(crate(30, 26, 7), 16, 9, 8, 3)
    lay(out, low, 9, 4)
    beam(out, (4, 27), (17, 16), 5, 'new_timber', 3)
    beam(out, (30, 15), (44, 26), 5, 'new_timber', 5)
    beam(out, (1, 28), (20, 28), 3.4, 'new_timber', 8)
    straw(out, (13, 26), 20, 4)
    lay(out, drawn(CHISEL, TOOL_INKS), 24, 27)

    return lay(out, drawn(FINIAL, TOOL_INKS), 18, 16)


def rack_frame():
    out = blank(34, 24)
    put(out, bamboo(34, 4, 3, base=0.44), 'bamboo', 0, 19)
    for i in range(3):
        lay(out, glazed(jar(SMALL_POT, 10 + i, base=0.56, gloss=0.2), i, 2, 'bronze'), 3 + i * 9, 6)

    put(out, bamboo(34, 4, 5, base=0.64), 'bamboo', 0, 15)
    for x in (0, 30):
        put(out, upright(bamboo, 4, 24, x + 2, base=0.6), 'bamboo', x, 0)

    put(out, bamboo(34, 4, 6, base=0.68), 'bamboo', 0, 2)
    for x in (0, 29):
        for y in (1, 14):
            knot(out, x, y)

    return out


def rack_broken():
    """Flat on the ground, one pot still whole, the oil of the others in a thin slick."""
    out = blank(*FRAME)
    lay(out, wet(42, 9, 'lamp'), 3, 28)
    beam(out, (6, 27), (12, 12), 4, 'bamboo', 5, base=0.62)
    lay(out, glazed(jar(POT, 11, base=0.54, gloss=0.2), 2, 4, 'bronze'), 14, 18)
    beam(out, (10, 14), (42, 26), 4, 'bamboo', 7, base=0.66)

    return shards(out, ((0, 2), (2, 31), (1, 38), (4, 25)), 28, ('clay', 'bronze'))


def rice_sacks():
    out = blank(33, 25)
    lay(out, lying_sack(21, 12, 5, base=0.56), 12, 13)

    return lay(out, tied_sack(19, 20, 1, stripe='rust_cloth'), 0, 0)


def rice_sacks_broken():
    """Slit down the side and fallen, the rice run out in front."""
    out = blank(*FRAME)
    lay(out, lying_sack(21, 11, 5, base=0.52), 26, 19)
    fallen = lying_sack(29, 15, 9, base=0.6, stripe='rust_cloth')
    for x in range(3, 15):
        gape = slice(5 + x // 4, 11 - x // 5)
        fallen.light[gape, x], fallen.ink[gape, x] = 0.12, 'tarp'
        fallen.light[4 + x // 4, x] = 0.95

    lay(out, fallen, 5, 14)
    lay(out, heap(15, 8, 6, 'lotus', base=0.72), 5, 19)
    lay(out, heap(29, 8, 7, 'lotus', base=0.84), 0, 22)

    return shaded(out, (2, 29, 40, 30), 0.3)
