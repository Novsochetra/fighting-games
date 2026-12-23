"""The far shore and what of it lies on the water. At the near end of the crossing it is a low line of
trees in the morning's haze, a fisher's hut among them; toward the far landing it is seen clearer: great
round crowns, their trunks pale in the dark under them, low again where the temple stands behind. Its
waterline goes out round spits of meadow and in at an inlet (bm_scene_crossing_spits.py)."""
import numpy as np
from PIL import Image

from bm_inks import SUN
from bm_kit_matter import noise
from bm_pieces import WEIGHTS
from bm_scene_crossing_bank import bank_life
from bm_scene_crossing_enclosure import enclosure
from bm_scene_crossing_grove import WIDE, brush, crowns, giant, giant_leaves, under_crowns
from bm_scene_crossing_hut import hut
from bm_scene_crossing_mist import FAR_BANKS, NEAR_BANKS, misted
from bm_scene_crossing_parts import SHORE, aired, clear, lay, only, picture, sunlit
from bm_scene_crossing_spits import edge, meadow, onto_bank, shone
from bm_scene_crossing_trees import low_line, palm, palm_head
from bm_scene_crossing_water import FINE, depth, mirrored

# (which palm, how tall, its trunk's place, how much of the haze it stands in)
PALMS = ((2, 64, 48, 0.5), (1, 50, 74, 0.54), (0, 60, 214, 0.46), (4, 34, 372, 0.24))
# those of them whose heads go in the wind (bm_scene_crossing_wind.py)
BLOWN = (2, 3)
# and the young one that hangs out over the inlet, before all the others: its head stays under the temple's first tier
LEANS = 3
# dark along its stem, that one is seen on the bright mist; its head is as far gone in the haze as the wood's
STEM, HEAD_HAZE = (3, 2, 1, 1), 0.42
# the further crowns lie in the blue of the distance, not in the gold of the haze
COOL = (174, 206, 197)
# crowns: (middle, top row, width, height, haze, how big its heads of leaves). Behind, in the haze
BEHIND = (
    (4, 112, 40, 26, 0.6, 6), (78, 104, 54, 34, 0.58, 7), (122, 119, 32, 19, 0.6, 5), (192, 122, 40, 17, 0.5, 5), (226, 128, 22, 11, 0.48, 4), (258, 111, 40, 29, 0.52, 6),
    (296, 110, 50, 30, 0.5, 6.4), (336, 109, 36, 31, 0.5, 5.6), (438, 113, 40, 27, 0.54, 5.6), (470, 124, 26, 16, 0.5, 4.2), (520, 111, 40, 29, 0.54, 5.6), (552, 122, 30, 19, 0.46, 4.6), (612, 92, 62, 48, 0.44, 8), (744, 82, 74, 56, 0.38, 9),
)
# the great ones along the bank: a few masses, each with its own light and its own shade
GREAT = ((284, 123, 32, 18, 0.42, 5.2), (322, 116, 44, 25, 0.36, 6), (350, 128, 26, 13, 0.34, 4.4), (444, 125, 30, 16, 0.36, 4.8), (584, 112, 46, 30, 0.3, 7),
         (630, 108, 50, 34, 0.3, 7.6), (712, 99, 66, 46, 0.24, 9), (764, 113, 36, 30, 0.26, 7))


def planted(out, number, whole):
    haze, x = PALMS[number][3], PALMS[number][2]
    tree = grown(number)
    head = palm_head(tree)
    lay(out, aired(only(tree, ~head), haze), x - tree.width // 2, SHORE - 2)

    return blown(out, number) if whole or number not in BLOWN else out


def grown(number):
    kind, tall, _, _ = PALMS[number]

    return palm(kind, tall, STEM) if number == LEANS else palm(kind, tall)


def blown(out, number, lean=0):
    """The head of one of them, `lean` columns down the wind."""
    tree, x = grown(number), PALMS[number][2]
    haze = HEAD_HAZE if number == LEANS else PALMS[number][3]

    return lay(out, aired(only(tree, palm_head(tree)), haze), x - tree.width // 2 + lean, SHORE - 2)


def trees(whole):
    """All of them on one level foot, the hazier the further off. `whole` has the leaves that the wind
    moves too: the water shows them, the strip itself leaves them to its flow."""
    out = clear(WIDE)
    if not whole:
        enclosure(misted(out, FAR_BANKS, veil=7))

    line = low_line(WIDE)
    lay(out, aired(line, 0.62), -90, SHORE - 5)
    lay(out, aired(line.crop((0, 0, 330, line.height)), 0.46), 0, SHORE)
    crowns(out, BEHIND, 40, COOL)
    giant(out)
    if whole:
        giant_leaves(out)

    for number in range(len(PALMS)):
        if number != LEANS:
            planted(out, number, whole)

    lay(out, aired(hut(), 0.1), 236, SHORE - 1)
    out = planted(brush(crowns(under_crowns(out), GREAT, 80)), LEANS, whole)
    # nothing of a tree goes on under the bank it stands on
    dry = np.arange(out.height)[:, None] <= SHORE

    return sunlit(only(out, dry), SUN['moat'], 0.2, 1)


def lying(image, seed=5, deep=19):
    """The shore upside down on the water, soft: its own colours half gone into the water's, whole where it
    meets the bank and torn open by more and more level ripples the further down it goes."""
    rgb, solid = mirrored(image, SHORE + 1, 1.9, 0.9, seed)
    down = np.arange(len(rgb))[:, None]
    water = FINE[np.clip(np.round(depth(SHORE + 1 + down[:, 0]) * 2), 0, 14).astype(int)][:, None]
    share = np.clip(0.34 + down / deep * 0.44, 0, 0.8)[..., None]
    calm = np.array(((96, 132, 98), (128, 160, 110), (160, 186, 126)), float)
    tone = calm[np.clip((rgb @ WEIGHTS - 92) // 42, 0, 2).astype(int)]
    ripple = noise((image.width, len(rgb)), (34, 1.6), seed) * 0.5 + 0.5
    solid &= (ripple > down / deep * 0.95 - 0.12) & (down < deep)

    return picture(np.round(tone * (1 - share) + water * share), solid)


def shore():
    foot = edge(WIDE)
    whole = clear(WIDE)
    whole.paste(lying(trees(True)), (0, SHORE + 1))
    whole.alpha_composite(onto_bank(trees(False), foot))
    pixels = np.asarray(whole).copy()
    meadow(pixels)
    shone(pixels, foot)

    return misted(bank_life(Image.fromarray(pixels), foot), NEAR_BANKS, 80)
