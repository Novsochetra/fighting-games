"""Crowns for the ring of trees out of the great tree's own clumps of leaves: each is cut whole out of the
painting and set down again somewhere else, so every crown is a shape of its own in one hand."""
from functools import lru_cache

import numpy as np
from PIL import Image

from bm_inks import LEAF
from bm_kit_heap_light import patchy
from bm_pieces import WEIGHTS, labelled
from bm_scene_sanctuary_trees import LEAF_STEPS, barky, gridded

# the clumps in the painting: (left, top, right, bottom)
CLUMPS = dict(
    a=(21, 40, 43, 55), b=(31, 29, 58, 41), c=(35, 49, 55, 62), d=(50, 32, 73, 44), e=(49, 17, 66, 28), f=(61, 19, 89, 34),
    g=(67, 5, 103, 20), h=(68, 42, 83, 50), i=(104, 10, 118, 19), j=(115, 14, 135, 28), k=(128, 28, 157, 42), l=(112, 39, 136, 49),
    m=(143, 42, 165, 53), n=(132, 49, 147, 56), o=(125, 52, 135, 61), p=(84, 14, 98, 21), q=(97, 16, 110, 25), r=(105, 21, 123, 31),
)
LIT = 1.45


@lru_cache
def leaves():
    """How light every leaf of the painting is, and which of them the light picks out."""
    rgb = np.asarray(gridded('great-tree')).astype(float)
    light = np.interp(rgb[..., :3] @ WEIGHTS, *zip(*LEAF_STEPS))
    leaf = (rgb[..., 3] > 0) & ~barky(rgb[..., :3])

    return light, leaf & (light >= LIT)


@lru_cache
def clump(name):
    """One clump by itself: the largest piece of light in its box. NaN is no leaf."""
    left, top, right, bottom = CLUMPS[name]
    light, lit = leaves()
    names, count = labelled(lit[top:bottom, left:right])
    largest = 1 + np.argmax([(names == one).sum() for one in range(1, count + 1)])

    return np.where(names == largest, light[top:bottom, left:right], np.nan)


def shade_of(mask, seed, deep):
    """The dark leaves a clump hangs over: its own shape, wider and lower, ragged along its foot."""
    height, width = mask.shape
    out = np.zeros_like(mask)
    ragged = patchy((width, height), (4, 3), seed)
    for down in range(-1, deep + 1):
        for across in range(-2, 3):
            if abs(across) + max(0, down - deep + 2) < 3:
                out |= np.roll(np.roll(mask, down, 0), across, 1) & (down + ragged * 2.2 < deep - 0.6)

    return out


def crown(size, places, seed, dim=0.0, deep=6):
    """`places`: (clump, left, top, how much darker), the hindmost first."""
    width, height = size
    tones = np.full((height, width), np.nan)
    for i, (name, left, top, darker) in enumerate(places):
        light = clump(name)
        whole = np.full((height + 40, width + 80), np.nan)
        whole[top + 20:top + 20 + light.shape[0], left + 40:left + 40 + light.shape[1]] = light
        whole = whole[20:-20, 40:-40]
        mask = ~np.isnan(whole)
        under = shade_of(mask, seed + i, deep)
        shade = np.where(patchy(size, (5, 3), seed + 30 + i) > 0.25, 1.0, 0.4)
        tones = np.where(under, shade, tones)
        tones = np.where(mask, np.maximum(whole - dim - darker, 1.3), tones)

    return tones


def leafy(tones):
    colours = LEAF['heap'][np.clip(np.nan_to_num(tones).round().astype(int), 0, 6)]
    solid = ~np.isnan(tones)

    return Image.fromarray(np.dstack([colours * solid[..., None], solid * 255]).astype(np.uint8))
