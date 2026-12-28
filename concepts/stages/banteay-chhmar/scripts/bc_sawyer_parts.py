"""The Stone Sawyer's parts, all cut from the pose with his saw held over his head (the fourth of
`sawyer-fight`), whose body shows whole. Points are read off a crop of it three times its size."""
import numpy as np

from bc_raider_cut import picture
from bc_raider_rig import Part, crop_polygon, mask_of

CROP = ((760, 130), 3)
VEST = (150, 134, 104, 255)
# rows from the hip to the neck and the shoulders, in the painting's pixels
HIP = (390, 820)
NECK = (410, 455)
NEAR_SHOULDER = (305, 505)
FAR_SHOULDER = (455, 490)
HEAD = [(318, 322), (330, 262), (372, 238), (430, 232), (500, 250), (530, 285), (512, 312),
        (512, 370), (505, 395), (478, 455), (440, 470), (400, 445), (360, 420), (335, 405),
        (318, 395), (265, 400), (232, 390), (240, 360), (228, 338), (280, 325), (322, 345)]
TORSO = [(262, 470), (300, 430), (345, 418), (400, 445), (460, 460), (500, 468), (515, 485),
         (520, 560), (478, 640), (470, 680), (495, 745), (505, 790), (525, 815), (510, 838),
         (232, 838), (228, 790), (258, 690), (270, 660), (300, 640), (300, 560), (285, 500)]
UPPER = [(130, 530), (190, 500), (240, 462), (305, 452), (338, 500), (326, 572), (290, 606),
         (212, 636), (132, 626), (96, 582)]
FORE = [(40, 420), (55, 385), (105, 370), (142, 390), (142, 468), (166, 470), (182, 562),
        (186, 612), (132, 632), (90, 592), (74, 480), (40, 470)]
THIGH = [(400, 815), (522, 815), (580, 900), (578, 945), (562, 990), (432, 994), (420, 900)]
SHIN = [(448, 972), (556, 972), (548, 1060), (538, 1120), (464, 1120), (456, 1040)]
FOOT = [(434, 1106), (542, 1106), (602, 1136), (664, 1170), (658, 1206), (434, 1206), (434, 1136)]


def at(point):
    return crop_polygon(*CROP, [point])[0]


def part(pixels, polygon, pivot, tip=None):
    mask = mask_of((pixels.shape[1], pixels.shape[0]), crop_polygon(*CROP, polygon))

    return Part(pixels, mask, at(pivot), None if tip is None else at(tip))


def painted_out(pixels, under, over, colour):
    """What the near arm hides of the vest, filled with the vest's own colour."""
    size = (pixels.shape[1], pixels.shape[0])
    hidden = mask_of(size, crop_polygon(*CROP, under)) & mask_of(size, crop_polygon(*CROP, over))
    out = pixels.copy()
    out[hidden & (out[..., 3] > 0)] = colour

    return out


def sawyer_parts():
    pixels = picture('sawyer-fight')
    body = painted_out(pixels, TORSO, UPPER, VEST)
    upper = part(pixels, UPPER, (290, 505), (135, 585))
    fore = part(pixels, FORE, (135, 585), (95, 425))
    light = pixels.copy()
    light[..., :3] = (light[..., :3].astype(float) * 1.18).clip(0, 255).astype(np.uint8)
    thigh = part(light, THIGH, (462, 842), (500, 975))
    shin = part(pixels, SHIN, (500, 975), (497, 1124))
    foot = part(pixels, FOOT, (497, 1124), (640, 1180))
    head = part(body, HEAD, NECK)
    torso = part(body, TORSO, HIP)

    return {'head': head, 'torso': torso, 'upper': upper, 'fore': fore, 'thigh': thigh,
            'shin': shin, 'foot': foot, 'far_upper': upper.shaded(0.74),
            'far_fore': fore.shaded(0.74), 'far_thigh': thigh.shaded(0.7),
            'far_shin': shin.shaded(0.68), 'far_foot': foot.shaded(0.68),
            'neck': (np.subtract(NECK, HIP) / 3), 'near_shoulder': (np.subtract(NEAR_SHOULDER, HIP) / 3),
            'far_shoulder': (np.subtract(FAR_SHOULDER, HIP) / 3), 'ankle': 25}
