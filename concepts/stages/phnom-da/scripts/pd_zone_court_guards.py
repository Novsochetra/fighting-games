"""The two pedestals in the water beside the tower's stair, each on a pier of its own, the guardian who
stayed on one, set back from the fight in the gold air. The guardian's face is worn blank."""
import numpy as np
from PIL import Image, ImageOps

import pd_statue
from pd_art import graded, painting, pieces
from pd_hill_court import lit_left
from pd_hill_kit import canvas, fewer_colours, hazed, picture_of, rgba, stand
from pd_zone_court_piers import OUT, PIER, in_the_water, pier
from pd_zone_court_wear import forsaken, worn_blank

# as tall as the Yeak is once he is stone again (FAR_ACROSS in pd_yeak_poses.py)
GUARD = 180
# the screen row of the water line at the piers' foot
FOOT = 142
# how wide a pedestal is
PEDESTAL = 44
AIR, GOLD = (192, 180, 146), (232, 196, 126)
# the darkest stone of the guardian against the sky, and of the pedestals under him: both paler than
# anyone who fights before them
DARKEST, CORE = 96, 94
COOL, RIM = (104, 106, 106), (255, 220, 134)
# rows over the water the gold of it rises into the stone, and how far
GLOW, GLOWS = 26, 0.34
KNEE = 34
# the screen row of the pedestals' caps
CAP = 102
LIGHT = np.array([0.3, 0.59, 0.11])
# the court's paving, the causeway's pier and the step up to it: from, to, and the screen's row they
# are walked on
PAVING, HIGHER = (140, 268, 152), ((108, 140, 120), (92, 108, 136))


def set_back(whole, line, stones):
    """The gold air before them: both stand behind whoever fights here, the Yeak and the hero, and are
    paler than either. The pedestals are round, their side away from the sun a little cooler, a gold
    rim on the other, and the light off the water climbs their feet."""
    aired = hazed(graded(whole, saturation=0.8), AIR, 0.38)
    pixels = lifted(rgba(aired), DARKEST)
    pixels[CAP:] = lifted(modelled(rgba(graded(whole, saturation=0.86)), stones), CORE)[CAP:]
    pixels = rgba(hazed(picture_of(pixels), GOLD, 0, GLOWS, (line - GLOW, line)))
    out = rgba(lit_left(picture_of(pixels), amount=0.6, deep=1))
    out[CAP:] = rgba(lit_left(picture_of(pixels), colour=RIM, amount=0.8, deep=2))[CAP:]

    return picture_of(out)


def lifted(pixels, darkest):
    """Every tone under `darkest` and `KNEE` more pressed up between the two, so the carving still
    shows in the shade."""
    light = pixels[..., :3] @ LIGHT
    solid, knee = pixels[..., 3] > 0, darkest + KNEE
    low = np.percentile(light[solid], 1)
    dark = solid & (light < knee)
    raised = darkest + np.clip((light - low) / (knee - low), 0, 1) * KNEE
    pixels[dark, :3] += (raised - light)[dark][:, None]

    return pixels


def modelled(pixels, stones):
    """Each pedestal round from its lit left to its cool right, the steps between ragged."""
    rows, columns = np.mgrid[0:pixels.shape[0], 0:pixels.shape[1]]
    ragged = np.random.default_rng(4).normal(0, 0.035, pixels.shape[:2])
    air = np.where(rows > FOOT - PIER, 0.36, 0.42)[..., None]
    pixels[..., :3] += (np.array(AIR, float) - pixels[..., :3]) * air
    for left, right in stones:
        across = (columns - left) / (right - left) + ragged
        for past, share in ((0.42, 0.16), (0.66, 0.2), (0.86, 0.18)):
            side = (across > past) & (columns < right) & (rows >= CAP) & (rows < FOOT - PIER + 1)
            pixels[side, :3] += (np.array(COOL) - pixels[side, :3]) * share

    return pixels


def statues():
    """The painting's pair and the pedestal between them, at the court's size."""
    pd_statue.WIDTH = GUARD

    return pieces(painting(pd_statue.without_flower(), GUARD, pd_statue.COLOURS))


def returned(soles=CAP + 2):
    """The other of the pair, the Yeak once he is stone again: what stands over the pedestal's cap, in
    the same air and the same sun, his carving only a little worn. Its middle is its middle column."""
    whole = ImageOps.mirror(worn_blank(ImageOps.mirror(pd_statue.tipped(statues()[0])), rounds=1))
    scene = canvas(whole.width + 40)
    middle = scene.width // 2
    stand(scene, whole, middle - whole.width // 2, FOOT - PIER + 1)

    return set_back(scene, FOOT, ()).crop((0, 0, scene.width, soles))


def guards(width, left, middles):
    scene = canvas(width)
    stones, piers = [], []
    found = statues()
    twin = worn_blank(pd_statue.tipped(pd_statue.sun_on_club(found[-1])))
    empty = forsaken(min(found, key=lambda one: one.height))
    for stone, name in ((empty, 'empty'), (twin, 'twin')):
        middle = left + middles[name]
        span = (middle - PEDESTAL // 2 - OUT, middle + PEDESTAL // 2 + OUT)
        scene.alpha_composite(Image.fromarray(pier(span[1] - span[0], middle)), (span[0], FOOT - PIER))
        stand(scene, stone, middle - stone.width // 2, FOOT - PIER + 1)
        stones.append((middle - PEDESTAL // 2, middle + PEDESTAL // 2))
        piers.append(span)

    floor = [(first + left, last + left, walk) for first, last, walk in (PAVING, *HIGHER)]

    return fewer_colours(in_the_water(set_back(scene, FOOT, stones), FOOT, piers, floor), 80)
