"""How a piece is toned for Sambor Prei Kuk: calmer than the raiders, its shade teal, its dry leaves straw and
nothing plum. Every function takes and gives an RGBA picture.
"""
import numpy as np
from PIL import Image

import sp_art as art
from bs_cut import hsv_rgb, rgb_hsv


def toned(image, sat=1.0, light=1.0, air=None, share=0.0):
    values = np.asarray(image.convert('RGBA')).astype(float)
    grey = values[..., :3] @ (0.3, 0.59, 0.11)
    rgb = (grey[..., None] + (values[..., :3] - grey[..., None]) * sat) * light
    if air:
        rgb += (np.array(air) - rgb) * share

    values[..., :3] = np.clip(rgb, 0, 255)
    values[values[..., 3] == 0] = 0

    return Image.fromarray(np.rint(values).astype(np.uint8), 'RGBA')


def calm_rim(image, keep=0.55):
    # the painter ran a bright cyan line down every right edge: a strong one turns to teal shade, a
    # pale one to plain stone
    values = np.asarray(image).astype(float)
    red, green, blue = values[..., 0], values[..., 1], values[..., 2]
    cyan = (blue > red + 20) & (green > red + 14) & (blue + green > 205)
    grey = values[..., :3].mean(axis=2)
    pale = cyan & (grey > 150)
    for channel, (shade, stone) in enumerate(((0.62, 0.96), (0.94, 0.95), (1.02, 0.86))):
        values[cyan, channel] = grey[cyan] * keep * shade + 10
        values[pale, channel] = grey[pale] * stone

    return Image.fromarray(np.clip(np.rint(values), 0, 255).astype(np.uint8), 'RGBA')


def teal_shade(values):
    # shade is blue-teal here: navy and indigo turn toward it
    hsv = rgb_hsv(values[..., :3].reshape(-1, 3) / 255)
    navy = (hsv[:, 0] > 0.57) & (hsv[:, 0] < 0.76) & (hsv[:, 1] > 0.12)
    hsv[navy, 0] = 0.545
    hsv[navy, 1] *= 0.8
    values[..., :3] = (hsv_rgb(hsv) * 255).reshape(values[..., :3].shape)

    return values


def strawed(image):
    # dry leaves and blades whose tips were painted rosy turn to straw
    values = np.asarray(image).astype(float)
    hsv = rgb_hsv(values[..., :3].reshape(-1, 3) / 255)
    rosy = ((hsv[:, 0] < 0.065) | (hsv[:, 0] > 0.93)) & (hsv[:, 1] < 0.55) & (hsv[:, 2] > 0.4)
    hsv[rosy, 0] = 0.1
    values[..., :3] = (hsv_rgb(hsv) * 255).reshape(values[..., :3].shape)

    return Image.fromarray(np.clip(np.rint(values), 0, 255).astype(np.uint8), 'RGBA')


def clean(image, navy=False):
    # no plum may come back from a blend
    values = art.unpurpled(np.asarray(image).astype(float))
    values = values if navy else teal_shade(values)
    values[values[..., 3] == 0] = 0

    return Image.fromarray(np.clip(np.rint(values), 0, 255).astype(np.uint8), 'RGBA')
