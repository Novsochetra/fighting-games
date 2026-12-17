"""Ta Prohm's court of the Great Tree, cut from the two pictures of the roads into it: the tunnels'
stones under the roof's warm slabs, both a step paler. `python3 chatgpt_tree.py`.
"""
import chatgpt_roof as roof
import chatgpt_tunnels as tunnels
from chatgpt_tiles import Sheet, ground, open_picture, save


def stone_colours(red, green, blue):
    # the court lies in the tree's own shade, greener than the tunnels
    red, green, blue = tunnels.graded(red, green, blue)

    return round(red * 0.82), round(green * 0.92), round(blue * 0.94)


def slab_colours(red, green, blue):
    red, green, blue = roof.graded(red, green, blue)

    return tuple(round(0.85 * one + 0.15 * cream) for one, cream in zip((red, green, blue), (250, 240, 200)))


def main():
    picture = open_picture('chatgpt-tunnels', stone_colours)
    sheet = Sheet(
        picture=picture,
        outline=(26, 28, 34),
        mortar=(32, 42, 44),
        shade=(58, 72, 92),
        stone_width=24,
        stones=tunnels.STONES,
        courses=tunnels.COURSES,
        slab_width=48,
        slabs=roof.SLABS,
        slab_rows=roof.SLAB_ROWS,
        ends_from=roof.SLABS[1],
        slab_picture=open_picture('chatgpt-roof', slab_colours),
    )

    save(ground('tpTree', sheet, picture.crop(tunnels.PIECES['tun-roots-l'])))


if __name__ == '__main__':
    main()
