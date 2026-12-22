"""The landings' rope posts lashed in a few slanting turns rather than barred, and the see-through
curl of water at a raiders' bow; both from the crossings' own pictures, never over them."""
import numpy as np
from PIL import Image

from pd_art import PIECES
from pd_zone_canal_glow import in_lamplight, west_lit
from pd_zone_canal_palm import palm_roof
from pd_zone_canal_piles import BEHIND, in_the_shade, middle_pile
from pd_zone_canal_roofs import coil

# the bow wave from its crest, at the left, back along the hull: # crest, + foam, o the silt it lifts,
# - its shade on the water
BOW = ['..#......##....................................',
       '......##+++##..................................',
       '.#..##+ooo+++##................................',
       '...#++oooooo+++##......#.......................',
       '.##+oooooooooooo+++##.....++...................',
       '#+oooo--ooooooo---oo+++##+..+++...++...........',
       '-oo--....--------...--oo+++.....++++...+++..++.',
       '..---..........---.....----..---......--.......']
BOW_TONES = {'#': (246, 240, 222, 250), '+': (222, 214, 184, 235), 'o': (184, 171, 136, 235),
             '-': (111, 95, 67, 190)}


def spray(width=58, height=22, left=6, foot=20):
    """The water a raiders' boat pushes off its bow: a low curl thrown ahead of the stem, broken into
    strokes as it runs back along the hull. The game turns it toward where the boat heads."""
    pixels = np.zeros((height, width, 4), np.uint8)
    for row, line in enumerate(BOW):
        for column, mark in enumerate(line):
            if mark in BOW_TONES:
                pixels[foot - len(BOW) + 1 + row, left + column] = BOW_TONES[mark]

    return Image.fromarray(pixels)


# the near landing's rope post: its columns, and the rows of its two lashings with where the turns lie
POSTS_LASHED = {'pd-stage-far': None, 'pd-stage-near': (88, 97, [(16, 29, (18, 22, 27)), (41, 59, (42, 47, 51, 56))])}


def relashed(pixels, columns, lashings):
    """The rope's bars painted out with the post's own wood, and laid again as slanting turns."""
    left, right = columns
    body = pixels[35, left:right].copy()
    rope = np.array((150, 128, 96))
    for top, foot, turns in lashings:
        for row in range(top, foot):
            solid = pixels[row, left:right, 3] > 0
            pixels[row, left:right][solid & (body[:, 3] > 0)] = body[solid & (body[:, 3] > 0)]

        for turn in turns:
            for step, column in enumerate(range(left, right)):
                row = turn + 1 - step // 3
                if pixels[row, column, 3] and body[step, 3]:
                    pixels[row, column, :3] = (rope * 0.55 + pixels[row, column, :3] * 0.45).astype(np.uint8)
                    pixels[row + 1, column, :3] = (pixels[row + 1, column, :3] * 0.7).astype(np.uint8)


# the far landing's post, thick and alone: columns from its lit edge to its dark one
WOOD = [(150, 116, 74), (176, 140, 90), (142, 108, 70), (120, 90, 60), (98, 72, 50), (74, 54, 40), (46, 33, 28)]
ROPE = [(196, 174, 130), (150, 126, 90), (92, 74, 54)]
FAR_POST = (11, 10, 68)
# what hung beside it, a rope with a weight like a second thinner post, comes away: these columns and rows
HUNG = (0, 11, 25, 67)


def far_post(pixels):
    """One thick mooring post in the ferry's own bamboo tones, two uneven wraps of rope round it: three
    turns under its head, with the rope's eye standing out, and two low ones with a coil hung on them."""
    left, right, top, foot = HUNG
    pixels[top:foot, left:right] = 0
    column, head, foot = FAR_POST
    pixels[head:foot - 2, column + len(WOOD):column + len(WOOD) + 2] = 0
    for row in range(head, foot):
        for across, tone in enumerate(WOOD):
            grain = (row * 5 + across * 11) % 31 < 3 or (across == 3 and row % 17 in (4, 5, 6, 7))
            tone = WOOD[min(len(WOOD) - 1, across + 1)] if grain else tone
            pixels[row, column + across] = (*tone, 255)
    pixels[head, column:column + len(WOOD)] = (*WOOD[1], 255)
    pixels[head, [column, column + len(WOOD) - 1]] = 0

    for turn, slope in ((27, 1), (30, 1), (34, 2), (53, 0), (56, 1)):
        wrap(pixels, (column - 1, turn), slope)
    coil(pixels, (column - 3, 55))


def wrap(pixels, corner, slope):
    """A turn of rope round the post, a pixel proud of it on both sides, falling to the right."""
    x, y = corner
    for step in range(len(WOOD) + 2):
        row = y + step * slope // 6
        pixels[row, x + step] = (*ROPE[0 if step < 4 else 1], 255)
        pixels[row + 1, x + step] = (*ROPE[1 if step < 3 else 2], 255)


# each landing's lamp on its picture, how far its pool lies, and how strong
LAMPS = {'pd-stage-near': ((78, 33), 48, 0.52), 'pd-stage-far': ((90, 47), 38, 0.4)}
# its walk line's row
WALK = 68
# how far the wind has the stall's hem on each of the far stage's frames
HEM = (0, 2, 4, 2)


def lashed_stage(name):
    pixels = np.array(Image.open(PIECES / f'lake/{name}.png').convert('RGBA'))
    lamp, reach, strength = LAMPS[name]
    wide = 128 if name == 'pd-stage-far' else pixels.shape[1]
    for frame, start in enumerate(range(0, pixels.shape[1], wide)):
        part = pixels[:, start:start + wide]
        if name == 'pd-stage-far':
            far_post(part)
            palm_roof(part, HEM[frame])
        else:
            left, right, lashings = POSTS_LASHED[name]
            relashed(part, (left, right), lashings)
            west_lit(part, 0.42, (60, 4, 109, WALK))
            middle_pile(part)

        for left, right in BEHIND[name.removeprefix('pd-stage-')]:
            in_the_shade(part[WALK + 6:, left:right])

        in_lamplight(part, lamp, reach, strength, WALK + 6)

    return Image.fromarray(pixels)
