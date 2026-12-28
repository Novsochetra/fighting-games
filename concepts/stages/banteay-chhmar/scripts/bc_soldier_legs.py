"""Legs that walk: thigh, shin and foot are cut from a painted pose, turned at the hip, the knee and
the ankle while they are still large, and only then put onto the game's pixels. A foot on the ground
goes back by the same whole number of pixels in every frame, so it never slides.
"""
from dataclasses import dataclass, field

import numpy as np

from bc_soldier_cut import CLEAR, Grid, masked, shrunk, turned

HALF_CYCLE = 4
FRAMES = 8


@dataclass
class Leg:
    """A leg in its picture: a polygon and two joints for thigh and shin; the foot with its ankle."""

    name: str
    thigh: tuple
    shin: tuple
    foot: tuple
    # over 1 for a leg its painting has in the dark
    light: float = 1.0
    cache: dict = field(default_factory=dict)


@dataclass
class Gait:
    """In game pixels: how far a planted foot goes back each frame, how high a foot swings, how high
    the hips stand over the ankles, how far each hip lies from the spot, the hips' drop in each frame."""

    pace: int
    lift: tuple
    hips: int
    aside: dict
    drop: tuple
    pitch: tuple
    ankle: int = 5


def piece(leg, polygon):
    pixels = masked(leg.name, polygon)
    if leg.light == 1:
        return pixels

    out = pixels.astype(float)
    out[..., :3] *= leg.light

    return out.clip(0, 255).astype(np.uint8)


def moved(pixels, source, target):
    """A piece laid so that its two joints come onto two others: turned, and stretched along itself."""
    (ax, ay), (bx, by) = source
    (cx, cy), (dx, dy) = target
    old, new = np.array([bx - ax, by - ay], float), np.array([dx - cx, dy - cy], float)
    old_long, new_long = np.hypot(*old), np.hypot(*new)
    along, onward = old / old_long, new / new_long
    down, across = np.mgrid[: pixels.shape[0], : pixels.shape[1]]
    x, y = across - cx, down - cy
    run = (x * onward[0] + y * onward[1]) * old_long / new_long
    side = -x * onward[1] + y * onward[0]
    from_x = np.round(ax + run * along[0] - side * along[1]).astype(int)
    from_y = np.round(ay + run * along[1] + side * along[0]).astype(int)
    inside = (from_x >= 0) & (from_x < pixels.shape[1]) & (from_y >= 0) & (from_y < pixels.shape[0])
    out = np.zeros_like(pixels)
    out[inside] = pixels[from_y[inside], from_x[inside]]

    return out


def knee_of(hip, ankle, thigh, shin):
    """The knee, always ahead of the line from hip to ankle; a reach too long straightens the leg."""
    gap = np.array(ankle, float) - hip
    far = np.hypot(*gap)
    reach = min(far, (thigh + shin) * 0.998)
    along = (thigh**2 - shin**2 + reach**2) / (2 * reach)
    out = np.sqrt(max(thigh**2 - along**2, 0))
    unit = gap / far

    return np.array(hip) + unit * along * (far / reach) + np.array([unit[1], -unit[0]]) * out


def long_of(joints):
    return float(np.hypot(joints[1][0] - joints[0][0], joints[1][1] - joints[0][1]))


def over(under, top):
    out = under.copy()
    solid = top[..., 3] > 0
    out[solid] = top[solid]

    return out


def leg_grid(leg, hip, ankle, step, spot):
    """Thigh and shin between two points of the picture's canvas, as cells round `spot`."""
    thigh_part, thigh_joints = leg.thigh
    shin_part, shin_joints = leg.shin
    knee = knee_of(hip, ankle, long_of(thigh_joints), long_of(shin_joints))
    shin = moved(piece(leg, shin_part), shin_joints, (knee, ankle))
    thigh = moved(piece(leg, thigh_part), thigh_joints, (hip, knee))

    return shrunk(over(shin, thigh), spot, step)


def foot_grid(leg, pitch, step):
    """The foot on its ankle, heel or toe up by `pitch` degrees; its spot is the ankle over the sole."""
    if pitch not in leg.cache:
        polygon, ankle, floor = leg.foot
        pixels = turned(piece(leg, polygon), pitch, ankle) if pitch else piece(leg, polygon)
        leg.cache[pitch] = shrunk(pixels, (ankle[0], floor), step, below=4)

    return leg.cache[pitch]


def sunk(foot):
    """How many rows of a turned foot are under its sole's line."""
    return int((foot.tones[foot.up:] != CLEAR).any(1).sum())


def foot_at(gait, frame, phase):
    """Where a foot is: (ahead of its hip, over the floor, pitch) in the frame, on the ground for half
    of the walk and in the air for the other half."""
    place = (frame + phase) % FRAMES
    reach = gait.pace * HALF_CYCLE / 2
    if place <= HALF_CYCLE:
        return round(reach - gait.pace * place), 0, gait.pitch[place]

    share = (place - HALF_CYCLE) / HALF_CYCLE
    ahead = round(-reach + 2 * reach * (0.5 - np.cos(np.pi * share) / 2))

    return ahead, gait.lift[place - HALF_CYCLE - 1], gait.pitch[place]


def leg_parts(leg, gait, frame, side, step):
    """[(cells, along, up)] of one leg in one frame, its foot last."""
    ahead, high, pitch = foot_at(gait, frame, 0 if side == 'near' else HALF_CYCLE)
    foot = foot_grid(leg, pitch, step)
    # a foot whose heel lifts stands on its toe, not through the floor
    high = max(high, sunk(foot))
    origin = np.array([600.0, 500.0])
    aside = gait.aside[side]
    hip = origin + np.array([aside, -(gait.hips + gait.ankle - gait.drop[frame])]) * step
    ankle = origin + np.array([aside + ahead, -(high + gait.ankle)]) * step
    limb = leg_grid(leg, hip, ankle, step, tuple(origin))

    return [(limb, 0, 0), (Grid(foot.tones, foot.ahead, foot.up), aside + ahead, high)]
