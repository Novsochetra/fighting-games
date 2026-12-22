"""The small things on the ground (`dress/<name>.png`), each on its shadow (`sink: 3`): fo- forest,
mo- moat, ra- ravine, fi- fig ruin, di- dig, te- terrace, rd- the raiders' camp, of- offerings,
cv- fallen carvings. Boxes are raw pixels of the sheets, from ../notes/art-review.md.

    python3 sp_dress.py [--look]
"""
from sp_dress_kit import grounded, main, piece
from sp_sacks import heap as sack_heap
from sp_zone_fig_rosette import rosette
from sp_zone_moat_bits import incense_pot, unblacked
from sp_zone_moat_quay import laterite_heap

FOREST, FOREST_B, NEAR = 'sp-tile-forest-dress-r2', 'sp-tile-forest-dress-r2b', 'sp-forest-near'
MOAT, RAVINE, FIG = 'sp-tile-moat-dress-r2', 'sp-tile-ravine-dress-r2b', 'sp-tile-fig-dress-r2b'
DIG, TERRACE = 'sp-tile-dig-dress-r2b', 'sp-tile-terrace-dress-r2'
CAMP, GIFTS, CARVED = 'sp-dress-raiders-r2', 'sp-dress-offerings-r2', 'sp-dress-carvings-r2b'

# the thorn's tips were painted pink-white
STRAW = ((196, 164, 104), 0.4)
# rock and brick that came out plum or too loud beside the raiders
RUST = ((158, 112, 76), 0.24)
LOW = dict(light=0.84, wash=RUST)
DARK = dict(sat=0.6, light=0.62, wash=((120, 82, 54), 0.22))

PIECES = {
    'fo-grass': (FOREST, (59, 95, 209, 337), dict(straw=True, height=26, thick=0, whole=True)),
    'fo-grass-tall': (FOREST_B, (60, 88, 215, 345), dict(straw=True, thick=0, whole=True)),
    'fo-grass-low': (FOREST_B, (60, 88, 215, 345), dict(straw=True, height=17, thick=0, whole=True)),
    'fo-cycad': (FOREST, (237, 171, 430, 338), dict(whole=True)),
    'fo-leaves': (FOREST, (434, 257, 653, 338), dict(whole=True)),
    'fo-branch': (FOREST, (678, 226, 928, 337), dict()),
    'fo-termites': (FOREST, (945, 185, 1118, 338), dict()),
    'fo-stump': (FOREST, (1141, 77, 1318, 337), dict(height=32)),
    'fo-stone': (FOREST, (58, 514, 273, 677), dict(height=17)),
    'fo-stone-low': (FOREST_B, (280, 490, 480, 680), dict(height=11, flip=True)),
    'fo-honey': (FOREST, (326, 526, 465, 676), dict(height=17, crisp=True)),
    'fo-fern': (FOREST, (511, 512, 637, 677), dict(straw=True, height=18, whole=True)),
    'fo-earth': (FOREST, (684, 563, 929, 677), dict(height=13)),
    'fo-bamboo': (FOREST, (974, 383, 1075, 677), dict()),
    'fo-seedling': (FOREST, (1126, 501, 1334, 676), dict(crisp=True, whole=True)),
    'fo-log': (NEAR, (1085, 375, 1568, 536), dict(height=19)),
    'fo-mound': (NEAR, (917, 349, 1082, 536), dict(height=34)),
    'mo-reeds': (MOAT, (52, 113, 191, 367), dict(straw=True, height=30, thick=0, whole=True)),
    'mo-slab': (MOAT, (457, 295, 720, 367), dict()),
    'mo-colonette': (MOAT, (755, 227, 1014, 367), dict()),
    'mo-bricks': (MOAT, (1050, 201, 1334, 367), LOW),
    'mo-grass': (MOAT, (40, 521, 191, 624), dict(straw=True, thick=0, whole=True)),
    'mo-pot': (MOAT, (215, 468, 358, 624), dict(height=16, crisp=True)),
    'mo-pot-wide': (MOAT, (384, 467, 550, 624), dict(height=14, crisp=True)),
    'mo-rope-post': (MOAT, (583, 409, 687, 624), dict(height=24)),
    'mo-laterite': (MOAT, (713, 526, 901, 624), dict()),
    'mo-stakes': (MOAT, (922, 419, 1045, 624), dict(height=24, whole=True)),
    'mo-candles': (MOAT, (1080, 484, 1317, 624), dict(width=22, crisp=True, whole=True)),
    'mo-lotus': (MOAT, (209, 132, 430, 368), dict(height=26, thick=0, whole=True)),
    'mo-stack': ('sp-hide-moat-r2', (967, 39, 1273, 737), dict(height=30)),
    'ra-rock': (RAVINE, (52, 184, 268, 318), dict()),
    'ra-rock-low': (RAVINE, (52, 184, 268, 318), dict(height=11, flip=True)),
    'ra-grass': (RAVINE, (312, 146, 465, 318), dict(straw=True, height=20, thick=0, whole=True)),
    'ra-thorn': (RAVINE, (486, 153, 743, 318), dict(straw=True, wash=STRAW, sat=0.5, thick=0.6, whole=True)),
    'ra-thorn-low': (RAVINE, (1202, 555, 1326, 650), dict(straw=True, wash=STRAW, sat=0.5, whole=True)),
    'ra-branch': (RAVINE, (768, 191, 984, 318), dict()),
    'ra-bricks': (RAVINE, (1022, 136, 1328, 318), LOW),
    'ra-pale-stones': (RAVINE, (49, 555, 212, 650), dict(whole=True)),
    'ra-stump': (RAVINE, (247, 427, 439, 650), dict()),
    'ra-basket': (RAVINE, (465, 451, 704, 650), dict(height=19)),
    'ra-rope': (RAVINE, (754, 433, 876, 650), dict(height=20)),
    'ra-jar': (RAVINE, (919, 421, 1096, 650), dict(height=22)),
    'ra-bridge-post': ('sp-raft-landings-r2b', (1000, 44, 1130, 395), dict(height=38, wash=RUST)),
    'ra-boulder': ('sp-ravine-near', (750, 459, 1007, 622), dict(wash=RUST, straw=True)),
    'ra-table': ('sp-ravine-near', (276, 440, 574, 622), dict()),
    'fi-leaves': (FIG, (56, 185, 301, 318), dict(width=28, whole=True)),
    'fi-root-loop': (FIG, (336, 79, 537, 318), dict(height=28)),
    'fi-fern': (FIG, (576, 140, 743, 324), dict(whole=True)),
    'fi-bricks': (FIG, (758, 120, 1142, 318), LOW),
    'fi-lotus-brick': (FIG, (1168, 151, 1317, 318), dict(height=17)),
    'fi-figs': (FIG, (56, 571, 254, 675), dict(width=22, whole=True)),
    'fi-seedling': (FIG, (74, 364, 242, 521), dict(height=17, whole=True)),
    'fi-finial': (FIG, (282, 397, 481, 674), dict(height=28, **LOW)),
    'fi-nest': (FIG, (775, 409, 1036, 674), dict(height=30)),
    'fi-tools': (FIG, (1042, 422, 1324, 674), dict(height=21)),
    'fi-sapling-heap': ('sp-fig-near', (532, 282, 837, 592), dict(height=36, whole=True)),
    'fi-colonette': ('sp-fig-near', (1343, 314, 1543, 592), dict(height=34)),
    'di-basket': (DIG, (66, 231, 260, 353), dict(height=14)),
    'di-hoes': (DIG, (285, 192, 456, 354), dict()),
    'di-soil': (DIG, (476, 262, 664, 353), dict()),
    'di-bricks': (DIG, (680, 192, 876, 353), LOW),
    'di-leaf-stone': (DIG, (1178, 237, 1282, 353), dict()),
    'di-rope': (DIG, (110, 405, 219, 606), dict(height=22)),
    'di-gourds': (DIG, (285, 412, 428, 606), dict(height=20)),
    'di-bench': (DIG, (470, 494, 882, 606), dict(width=44)),
    'di-stump': (DIG, (900, 435, 1098, 606), dict()),
    'di-lintels': ('sp-dig-near-r2b', (270, 387, 444, 565), dict(height=30)),
    'di-table': ('sp-dig-near-r2b', (476, 397, 731, 565), dict(height=26)),
    'di-baskets': ('sp-dig-near-r2b', (759, 476, 1117, 564), dict(width=58)),
    'di-windlass': ('sp-dig-near-r2b', (1140, 394, 1338, 565), dict(height=28)),
    'di-shoring': ('sp-dig-near-r2b', (38, 365, 239, 565), dict(height=40)),
    # the carvings the raiders dug out, in lamplight
    'di-pediment': ('sp-dress-carvings-r2', (36, 45, 458, 366), dict(height=30, **DARK)),
    'di-colonette': (CARVED, (542, 30, 940, 362), dict(height=20, **DARK)),
    'di-pedestal': (CARVED, (990, 23, 1351, 362), dict(height=26, **DARK)),
    'te-grass': (TERRACE, (64, 202, 225, 337), dict(straw=True, thick=0, whole=True)),
    'te-slab': (TERRACE, (268, 120, 393, 336), dict()),
    'te-colonette': (TERRACE, (449, 169, 712, 336), dict()),
    'te-incense': (TERRACE, (752, 153, 960, 336), dict()),
    'te-bricks': (TERRACE, (993, 159, 1321, 337), LOW),
    'te-garland': (TERRACE, (268, 432, 385, 657), dict()),
    'te-pry-bar': (TERRACE, (432, 432, 601, 657), dict()),
    'te-finial': (TERRACE, (647, 521, 753, 656), dict()),
    'te-candles': (TERRACE, (808, 497, 1074, 656), dict(width=22, crisp=True, whole=True)),
    'te-rope': (TERRACE, (1136, 432, 1248, 657), dict()),
    'te-rubble': ('sp-terrace-props', (564, 530, 914, 707), dict(width=36)),
    'te-plinth': ('sp-terrace-props', (59, 536, 315, 706), dict()),
    'rd-tarp-bricks': (CAMP, (48, 68, 398, 361), dict(height=30)),
    'rd-tripod': (CAMP, (432, 60, 662, 361), dict(height=34, crisp=True)),
    'rd-tools': (CAMP, (698, 73, 926, 361), dict(height=30)),
    'rd-panel': (CAMP, (976, 68, 1330, 361), dict(height=30)),
    'rd-bench': (CAMP, (48, 420, 315, 701), dict(height=30)),
    'rd-wood': (CAMP, (355, 501, 585, 701), dict(height=20)),
    'rd-sack': (CAMP, (798, 566, 904, 701), dict(height=15)),
    'rd-yoke': (CAMP, (928, 457, 1330, 700), dict(width=40)),
    'rd-gourds': ('sp-breakables-camp', (136, 40, 553, 393), dict(height=27)),
    'rd-sacks': ('sp-breakables-camp', (704, 64, 1025, 392), dict(height=24)),
    'of-spirit-house': (GIFTS, (85, 17, 265, 355), dict()),
    'of-candles': (GIFTS, (308, 176, 617, 355), dict(width=28, crisp=True, whole=True)),
    'of-fruit': (GIFTS, (659, 119, 940, 355), dict(height=16, crisp=True)),
    'of-oil-bowls': (GIFTS, (980, 272, 1312, 355), dict(width=32, crisp=True, whole=True)),
    'of-incense': (GIFTS, (85, 413, 264, 725), dict(height=26, crisp=True)),
    'of-lotus': (GIFTS, (351, 501, 579, 725), dict(height=18, crisp=True)),
    'of-krama-stone': (GIFTS, (677, 456, 928, 725), dict(height=24)),
    'of-garland-stone': (GIFTS, (999, 457, 1230, 725), dict(height=24)),
    'of-pots': ('sp-fig-near', (851, 410, 1061, 592), dict(height=22)),
    'cv-pediment': ('sp-dress-carvings-r2', (36, 45, 458, 366), dict(height=30)),
    'cv-pediment-half': (CARVED, (25, 17, 490, 362), dict(height=28)),
    'cv-colonette': (CARVED, (542, 30, 940, 362), dict(height=20)),
    'cv-pedestal': (CARVED, (990, 23, 1351, 362), dict(height=26)),
    'cv-finial': (CARVED, (25, 419, 263, 747), dict(height=28)),
    'cv-beads': (CARVED, (659, 612, 1016, 747), dict(width=34)),
    'cv-lintel': ('sp-moat-near', (795, 504, 1011, 621), dict()),
    'cv-pedestal-side': ('sp-fig-near', (335, 415, 514, 592), dict(height=24)),
}

# only these grow: on stone, brick and clay a cool shade is a shade and no emerald leaf
GREEN = {'fo-cycad', 'fo-stump', 'mo-reeds', 'mo-lotus', 'mo-grass', 'mo-stakes', 'fi-leaves', 'fi-fern', 'fi-figs', 'fi-seedling',
         'fi-nest', 'fi-sapling-heap', 'of-fruit', 'of-lotus'}

# what lies about in more than one zone wears the grass of the one it is seen most in
FOOT = {'rd': 'fo', 'of': 'fo', 'cv': 'mo'}

# what a painting got wrong, put right on the cut piece (sp_zone_moat_bits.py, sp_zone_moat_quay.py)
REDRAWN = {
    'of-incense': incense_pot,
    'mo-laterite': lambda _: laterite_heap(),
    'rd-gourds': lambda cut: unblacked(cut, gold=True),
    'rd-sacks': lambda _: sack_heap(),
    'fi-lotus-brick': lambda _: rosette(),
}


def build():
    out = {}
    for name, (sheet, box, size) in PIECES.items():
        size = dict(size)
        thick = size.pop('thick', 1.0)
        zone = FOOT.get(name[:2], name[:2])
        cut = piece(sheet, box, zone, leaves=name in GREEN, **size)
        out[name] = grounded(REDRAWN.get(name, lambda same: same)(cut), zone, name, thick=thick)

    return out


if __name__ == '__main__':
    main(build, 'dress-small')
