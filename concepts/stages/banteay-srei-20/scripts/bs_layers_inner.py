"""The layers of the four inner zones, each a list of pieces cut from its paintings (box in painting
pixels, scale) and laid on a 216-row strip (x, foot row), then hazed into the zone's air:

    wall     red dawn: the inner enclosure and its three towers (far), gallery, gate and tower
             (mid), stone posts, a guardian, a frangipani, the raiders' tent (near), fallen stones
             and the gate passage's pillars in front
    burn     under smoke: a sooted enclosure (far), ruined galleries and the crane tower (mid), the
             raiders' awning, crates, logs, a fire basket and a cart (near), charred beams in front
    terrace  sunrise: the moat's wall and the wall's buildings hazed gold, guardians, a frangipani,
             a lamp, an offering and a lotus urn (near), the inner gate's pillars in front
    court    the sun is up: the three towers (once, anchored to the court), one thin smoke column
"""
from bs_art import AIR, save
from bs_layer_kit import band, faded_ends, finished, front, hazed, joined, strip, toward
from bs_smoke import plume

FAR_WALL = (0, 121, 1568, 424)
FAR_WALL_HALF = (0, 121, 760, 424)
WALL_MID = [(0, 114, 787, 572), (818, 202, 1142, 573), (1168, 103, 1568, 572)]
WALL_NEAR = [(39, 333, 112, 541), (316, 276, 485, 541), (480, 183, 776, 541), (797, 321, 885, 541),
             (899, 307, 1272, 542), (1301, 264, 1530, 541)]
STONE_FRONT = [(0, 359, 300, 672), (300, 440, 640, 672), (680, 500, 900, 672), (930, 359, 1160, 672),
               (1160, 470, 1430, 672), (1430, 470, 1568, 672)]
BURN_MID = [(22, 261, 462, 593), (500, 260, 802, 594), (820, 280, 1155, 593), (1152, 72, 1544, 593)]
BURN_NEAR = [(20, 160, 300, 515), (310, 270, 510, 515), (525, 250, 835, 515), (845, 380, 1090, 515),
             (1110, 290, 1265, 515), (1285, 300, 1545, 515)]
BURN_FRONT = [(0, 417, 550, 672), (570, 397, 1568, 672)]
TERRACE_NEAR = [(57, 248, 269, 599), (473, 88, 829, 599), (822, 206, 962, 599), (978, 264, 1252, 599),
                (1275, 174, 1509, 599)]


def cut(name, boxes, scale):
    return [band(name, box, scale) for box in boxes]


def far_band(zone, scale, share, foot, rows=None, gain=None):
    whole = band('bs-wall-far', FAR_WALL, scale)
    half = band('bs-wall-far', FAR_WALL_HALF, scale)
    wall = faded_ends(joined([whole, half]), 12)
    if gain:
        wall = toward(wall, gain, 0.5)

    return finished(strip(wall.width, [(hazed(wall, zone, share, foot_extra=0.1), 0, foot)]), 40)


PLUME_COLOURS = {
    'wall': ((246, 124, 48), (58, 40, 40), (255, 176, 120), (150, 92, 80)),
    'burn': ((255, 130, 44), (30, 22, 24), (255, 150, 80), (90, 44, 30)),
    'court': ((240, 120, 56), (70, 58, 60), (255, 208, 150), (170, 112, 92)),
}


def smoke(zone, width, places):
    # tall plumes leaning left with the morning air, widening as they climb: (x, foot, height, seed)
    items = [(plume(height, round(height * 0.62), PLUME_COLOURS[zone], seed=seed, lean=0.7), x, foot)
             for x, foot, height, seed in places]

    return finished(strip(width, items), 32)


def wall_layers():
    gallery, gate, tower = cut('bs-wall-mid', WALL_MID, 0.2)
    post, guardian, frangipani, tripod, tent, blocks = cut('bs-wall-near', WALL_NEAR, 0.2)
    guardian, post = toward(guardian, (170, 98, 80), 0.35), toward(post, (170, 98, 80), 0.35)
    mid = [(gallery, 0, 178), (gate, 200, 178), (tower, 330, 178), (gallery, 470, 178), (gate, 660, 178)]
    near = [(tent, 30, 186), (post, 130, 186), (post, 150, 186), (frangipani, 210, 186), (tripod, 300, 186),
            (blocks, 360, 186), (guardian, 480, 186), (frangipani, 600, 186), (post, 700, 186), (post, 720, 186)]
    stones = [front(piece, 'wall') for piece in cut('bs-stone-front', STONE_FRONT, 0.12)]
    fronts = [(stones[0], 40, 232), (stones[1], 300, 236), (stones[3], 640, 234), (stones[4], 980, 236)]

    return {
        'wall-far': far_band('wall', 0.26, 0.3, 150),
        'wall-smoke': smoke('wall', 520, [(120, 152, 150, 4), (360, 150, 130, 11)]),
        'wall-mid': finished(hazed(strip(760, mid), 'wall', 0.18, foot_extra=0.08, top=80), 48),
        'wall-near': finished(hazed(strip(900, near), 'wall', 0.06), 48),
        'wall-front': finished(strip(1200, fronts), 32),
        'wall-pillars': pillars('wall'),
    }


def pillars(zone):
    found = cut('bs-gate-pillars-front', [(96, 0, 302, 672), (486, 0, 691, 672), (876, 0, 1080, 672)], 0.33)
    dark = [front(piece, zone, 0.12) for piece in found]

    return finished(strip(900, [(dark[0], 40, 216), (dark[1], 190, 216), (dark[2], 340, 216)]), 32)


def burn_layers():
    ruins = cut('bs-burn-mid', BURN_MID, 0.22)
    awning, crates, columns, logs, basket, cart = cut('bs-burn-near', BURN_NEAR, 0.15)
    mid = [(ruins[0], 24, 180), (ruins[1], 130, 180), (ruins[3], 230, 180), (ruins[2], 360, 180),
           (ruins[0], 470, 180), (ruins[1], 620, 180)]
    near = [(awning, 20, 188), (crates, 100, 188), (columns, 180, 188), (logs, 300, 188), (basket, 380, 188),
            (cart, 450, 188), (crates, 560, 188), (columns, 650, 188), (basket, 760, 188), (logs, 820, 188)]
    beams = [front(piece, 'burn', 0.7) for piece in cut('bs-burn-front', BURN_FRONT, 0.12)]

    return {
        'burn-far': far_band('burn', 0.24, 0.45, 160, gain=(70, 40, 38)),
        'burn-smoke': smoke('burn', 640, [(40, 172, 170, 5), (250, 168, 190, 9), (460, 174, 160, 13)]),
        # both ends dissolve, so wherever the strip's end comes into view it closes as smoke, not a cut
        'burn-mid': finished(hazed(faded_ends(strip(760, mid), 32), 'burn', 0.24, foot_extra=0.1, top=80), 48),
        'burn-near': finished(toward(faded_ends(strip(900, near), 24), (92, 58, 60), 0.3), 48),
        'burn-front': finished(strip(1200, [(beams[0], 80, 236), (beams[1], 600, 240)]), 32),
    }


def terrace_layers():
    guardian, frangipani, lamp, offering, urn = cut('bs-terrace-near', TERRACE_NEAR, 0.17)
    # the grey-green statues and urn warmed into the sunrise, so the zone's stone is one stone
    guardian, lamp, urn = (toward(piece, (196, 120, 86), 0.32) for piece in (guardian, lamp, urn))
    gallery, gate, tower = cut('bs-wall-mid', WALL_MID, 0.17)
    moat_far = band('bs-moat-far', (0, 129, 1568, 475), 0.24)
    near = [(guardian, 30, 186), (frangipani, 120, 186), (lamp, 230, 186), (offering, 300, 186),
            (urn, 400, 186), (frangipani, 520, 186), (lamp, 640, 186), (guardian, 760, 186)]
    mid = [(gallery, 0, 168), (tower, 200, 168), (gate, 330, 168), (gallery, 440, 168), (tower, 640, 168)]
    far = faded_ends(joined([moat_far, moat_far.crop((0, 0, 200, moat_far.height))]), 12)

    return {
        'terrace-far': finished(strip(far.width, [(hazed(far, 'terrace', 0.55), 0, 140)]), 40),
        'terrace-mid': finished(hazed(strip(760, mid), 'terrace', 0.32, foot_extra=0.1, top=80), 48),
        'terrace-near': finished(hazed(strip(900, near), 'terrace', 0.04), 48),
        'terrace-pillars': pillars('terrace'),
    }


def court_layers():
    towers = band('bs-court-sanctuary', (40, 14, 1440, 612), 0.27)
    towers = hazed(towers, 'court', 0.1)

    return {
        'court-towers': finished(strip(towers.width + 40, [(towers, 20, 182)]), 56),
        'court-smoke': smoke('court', 400, [(250, 150, 140, 6)]),
    }


if __name__ == '__main__':
    for make in (wall_layers, burn_layers, terrace_layers, court_layers):
        for name, image in make().items():
            save(image, f'{name}.png')
            print(name, image.size, AIR and '')
