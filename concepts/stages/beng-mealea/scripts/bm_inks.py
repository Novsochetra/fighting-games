"""Every colour of Beng Mealea, as ramps from dark to light: the shade cooler, the light warmer. All
artists paint in these, so eight hands make one mission.

    from bm_inks import LEAF, NEW_TIMBER, OUTLINE, STONE, in_light
    STONE['roof']                   # a zone's own stone; index 0 is its darkest joint
    in_light(NEW_TIMBER, 'heap')    # what every zone has, in that zone's light
    onto(picture, inks('stone', 'moss', 'new_timber', zone='field'))    # a painting onto them

Flames, lamps and her light shine by themselves: use them as they are in every zone.
"""
import numpy as np

from bm_inks_zones import LEAF, MOSS, ODD_STONE, SKY, STONE, ZONES
from bm_kit_matter import ramp

LATERITE = ramp('#2b1b19', '#4c2620', '#743324', '#a04628', '#c86230', '#e78a45', '#f9b56a', '#ffdc9f')
EARTH = ramp('#271f1a', '#443022', '#66452b', '#8a6036', '#b08247', '#d4a95f', '#efd08a')
STRAW = ramp('#3b2f21', '#67502c', '#98793a', '#c9a64c', '#edce6d', '#fdeba6')
BARK = ramp('#2b302c', '#4c4f44', '#787461', '#a89c7b', '#d5c79c', '#f3e8c2')
ROOT = ramp('#2f2720', '#524130', '#7d613f', '#ab885a', '#d6b47c', '#f3dcae')

# new timber holds and old timber drops: never both in one piece
NEW_TIMBER = ramp('#3b2417', '#68391a', '#9c5a1d', '#cf8429', '#f0ad3e', '#ffd268', '#ffefad')
OLD_TIMBER = ramp('#232c32', '#3b484d', '#5a696b', '#7f8e8a', '#a8b1a1', '#d0d3b8', '#f0efd8')
BAMBOO = ramp('#28341f', '#475520', '#717924', '#a39d30', '#d0c044', '#efe070', '#fcf4b4')
ROPE = ramp('#3c2a20', '#664a2e', '#946f3f', '#c29a57', '#e5c480', '#fae7b8')

TARP = ramp('#2b3029', '#4a4f3c', '#73714f', '#a19766', '#cdbb80', '#ecdca6', '#fbf4d2')
KRAMA = ramp('#3c1513', '#6c1d1a', '#a2271f', '#d63e28', '#f36d3d', '#ffab72')
RUST_CLOTH = ramp('#331c18', '#5c2e1f', '#8a4526', '#b96431', '#de9049', '#f7c17c')
INDIGO = ramp('#14212f', '#1d3753', '#28547f', '#3e78a8', '#6ea3c5', '#b2d0dc')

CLAY = ramp('#34201a', '#5e3422', '#8e4f2c', '#bc713e', '#e09d5b', '#f8cd93')
BRONZE = ramp('#1f302b', '#40482d', '#75662b', '#ad8a34', '#dfba4c', '#fdec9f')
IRON = ramp('#19232a', '#2c3b45', '#485963', '#71848b', '#a9b9b6', '#e6ece0')
LOTUS = ramp('#565a3e', '#8f8c62', '#c4b682', '#e6d6a4', '#f8edc6', '#fffef2')
MARIGOLD = ramp('#5c2711', '#a04512', '#e07614', '#fca621', '#ffcd45', '#ffed96')

# amber is a raider's lamp and is true; pale jade is hers and may lie
FLAME = ramp('#5e1d12', '#a5320f', '#e35a17', '#fb9324', '#ffc844', '#fff096', '#fffde2')
LAMP = ramp('#4b2715', '#8c4a17', '#d27f1f', '#f8b040', '#ffdb80', '#fff6cc')
# any zone's stone close to a lamp, step for step (`relit`)
LAMPLIT = ramp('#23211f', '#432d22', '#744525', '#a8662a', '#d68f37', '#f2b84f', '#fedb80', '#fff5c6')
HER_LIGHT = ramp('#133f3f', '#1f6b63', '#54a390', '#98d9b4', '#d0f5d6', '#f5ffee')

WATER = dict(
    moat=ramp('#0f3438', '#155054', '#207070', '#4a9290', '#8bb692', '#d5d68a', '#fbe9a4', '#fffbe0'),
    flood=ramp('#10252f', '#173e51', '#215c75', '#3b7f97', '#74adb9', '#b9dcd9', '#f3fbf0'),
    blue=ramp('#0b2834', '#0f3e4e', '#18586a', '#2e7c88', '#63aba9', '#aedbcb', '#eaf9e8'),
)

# one colour a zone: the line round every piece; what a kit's walls sink into; the air before far
# things; the light on an upper left edge
OUTLINE = dict(moat=(15, 41, 45), field=(16, 37, 31), roof=(20, 38, 58), **{'pass': (19, 29, 41)}, heap=(10, 34, 42))
SHADE = dict(moat=(22, 58, 60), field=(18, 46, 38), roof=(28, 52, 74), **{'pass': (24, 38, 56)}, heap=(14, 44, 54))
HAZE = dict(moat=(207, 224, 189), field=(195, 208, 137), roof=(243, 207, 134), **{'pass': (143, 182, 198)}, heap=(95, 159, 160))
SUN = dict(moat=(251, 243, 189), field=(251, 230, 120), roof=(255, 214, 122), **{'pass': (228, 243, 238)}, heap=(201, 239, 221))

BY_ZONE = dict(stone=STONE, odd_stone=ODD_STONE, moss=MOSS, leaf=LEAF, sky=SKY)
SHARED = dict(
    laterite=LATERITE, earth=EARTH, straw=STRAW, bark=BARK, root=ROOT, new_timber=NEW_TIMBER, old_timber=OLD_TIMBER,
    bamboo=BAMBOO, rope=ROPE, tarp=TARP, krama=KRAMA, rust_cloth=RUST_CLOTH, indigo=INDIGO, clay=CLAY, bronze=BRONZE,
    iron=IRON, lotus=LOTUS, marigold=MARIGOLD,
)
SHINING = dict(flame=FLAME, lamp=LAMP, lamplit=LAMPLIT, her_light=HER_LIGHT)
WATERS = {f'water_{name}': colours for name, colours in WATER.items()}

# how the light of a zone multiplies a lit tone, and how far a dark one goes to its shade
CAST = dict(
    moat=((1.0, 1.0, 0.94), 0.3), field=((0.98, 1.0, 0.8), 0.35), roof=((1.0, 0.94, 0.78), 0.3),
    **{'pass': ((0.88, 0.93, 1.0), 0.45)}, heap=((0.82, 0.88, 0.9), 0.5),
)
WEIGHTS = np.array([0.3, 0.59, 0.11])


def in_light(colours, zone):
    """A shared ramp as it looks in `zone`: as light step by step, its darks turned to the shade."""
    tint, share = CAST[zone]
    shade = np.array(SHADE[zone], float)
    dark = np.linspace(1, 0, len(colours))[:, None] ** 2 * share
    turned = shade * (colours @ WEIGHTS / (shade @ WEIGHTS))[:, None]
    lit = colours * (1 + (np.array(tint) - 1) * (1 - dark))
    red, green, blue = np.clip(lit * (1 - dark) + turned * dark, 0, 255).T
    # red cloth in blue shade would be plum: it goes brown instead
    blue = np.where(red > green, np.minimum(blue, green), blue)

    return np.column_stack([red, green, blue]).round()


def inks(*names, zone):
    """One palette for `onto` out of ramps by name, in the light of `zone`."""
    cast = {name: in_light(colours, zone) for name, colours in SHARED.items()}
    here = {name: ramps[zone] for name, ramps in BY_ZONE.items()}
    known = {**cast, **here, **WATERS, **SHINING}

    return np.unique(np.concatenate([np.array([OUTLINE[zone]], float), *(known[name] for name in names)]), axis=0)
