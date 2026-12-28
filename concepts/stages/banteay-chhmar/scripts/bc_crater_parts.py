"""The Crate Bearer's parts, cut from the first pose of `crate-walk`, where his arm hangs clear of
his body. Points are read off a crop of it three times its size. The crate and the hook are not cut:
they are drawn a pixel at a time (bc_raider_crate.py), so that the crate can crack and break."""
import numpy as np

from bc_raider_cut import picture
from bc_raider_rig import Part, crop_polygon, mask_of

CROP = ((30, 160), 3)
VEST = (132, 80, 40, 255)
HIP = (430, 600)
NECK = (505, 225)
NEAR_SHOULDER = (318, 290)
FAR_SHOULDER = (500, 295)
HEAD = [(312, 160), (322, 132), (370, 108), (425, 100), (465, 52), (520, 32), (562, 40),
        (592, 70), (604, 115), (592, 150), (592, 190), (576, 222), (540, 236), (488, 218),
        (448, 184), (400, 165), (350, 166)]
TORSO = [(290, 215), (385, 165), (450, 182), (490, 215), (545, 236), (582, 238), (600, 290),
         (592, 380), (566, 490), (562, 545), (580, 600), (592, 630), (520, 645), (262, 632),
         (262, 590), (292, 540), (302, 480), (282, 440), (284, 380), (262, 300)]
UPPER = [(232, 252), (300, 222), (372, 240), (396, 300), (384, 372), (334, 424), (272, 440),
         (250, 470), (200, 492), (138, 470), (134, 420), (168, 360), (198, 318)]
FORE = [(138, 432), (254, 432), (238, 520), (218, 600), (246, 622), (244, 700), (200, 716),
        (140, 692), (120, 640), (128, 560), (130, 480)]
THIGH = [(455, 610), (615, 625), (668, 720), (690, 790), (700, 885), (530, 892), (522, 800),
         (470, 730)]
SHIN = [(548, 868), (684, 868), (676, 950), (690, 1000), (612, 1012), (576, 996), (562, 950)]
FOOT = [(574, 988), (690, 982), (704, 1022), (752, 1040), (812, 1070), (800, 1096),
        (570, 1096), (564, 1048)]


def at(point):
    return crop_polygon(*CROP, [point])[0]


def part(pixels, polygon, pivot, tip=None):
    mask = mask_of((pixels.shape[1], pixels.shape[0]), crop_polygon(*CROP, polygon))

    return Part(pixels, mask, at(pivot), None if tip is None else at(tip))


def painted_out(pixels):
    """What the near arm hides of the vest, filled with the vest's own colour."""
    size = (pixels.shape[1], pixels.shape[0])
    hidden = mask_of(size, crop_polygon(*CROP, TORSO)) & mask_of(size, crop_polygon(*CROP, UPPER))
    out = pixels.copy()
    out[hidden & (out[..., 3] > 0)] = VEST

    return out


def crater_parts():
    pixels = picture('crate-walk')
    body = painted_out(pixels)
    upper = part(pixels, UPPER, NEAR_SHOULDER, (190, 448))
    fore = part(pixels, FORE, (190, 448), (182, 652))
    thigh = part(pixels, THIGH, (540, 645), (610, 862))
    shin = part(pixels, SHIN, (610, 862), (628, 1000))
    foot = part(pixels, FOOT, (628, 1000), (770, 1072))
    head = part(body, HEAD, NECK)
    torso = part(body, TORSO, HIP)

    return {'head': head, 'torso': torso, 'upper': upper, 'fore': fore, 'thigh': thigh,
            'shin': shin, 'foot': foot, 'far_upper': upper.shaded(0.72),
            'far_fore': fore.shaded(0.68), 'far_thigh': thigh.shaded(0.68),
            'far_shin': shin.shaded(0.66), 'far_foot': foot.shaded(0.66),
            'neck': np.subtract(NECK, HIP) / 3,
            'near_shoulder': np.subtract(NEAR_SHOULDER, HIP) / 3,
            'far_shoulder': np.subtract(FAR_SHOULDER, HIP) / 3, 'ankle': 32}
