"""Frames of the older raiders' sheets, recoloured to lie under the new ones."""
import numpy as np
from PIL import Image

from sp_raiders_paths import ENEMIES


def old_frame(sheet, row, column, box, feet, onto, at):
    """a frame of an old sheet, its feet point set on `at` of a cell `onto` big"""
    width, height = box
    image = Image.open(ENEMIES / f'{sheet}.png').convert('RGBA')
    cut = image.crop((column * width, row * height, (column + 1) * width, (row + 1) * height))
    cell = Image.new('RGBA', onto)
    cell.paste(cut, (at[0] - feet[0], at[1] - feet[1]))

    return np.array(cell).astype(float)


def recolour(cell, table):
    """every colour of an old sheet turned into the new one its table's nearest entry names"""
    out = cell.copy()
    solid = cell[..., 3] > 0
    old = np.array(list(table), float)
    new = np.array(list(table.values()), float)
    gaps = np.abs(cell[solid][:, None, :3] - old[None]).sum(axis=-1)
    out[solid, :3] = new[gaps.argmin(axis=1)]

    return out


def widened(cell, feet, by):
    """an old frame's legs made bigger about its feet, every pixel kept whole"""
    ys, xs = np.mgrid[0:cell.shape[0], 0:cell.shape[1]]
    u = np.round(feet[0] + (xs - feet[0]) / by).astype(int)
    v = np.round(feet[1] + (ys - feet[1]) / by).astype(int)

    return cell[v.clip(0, cell.shape[0] - 1), u.clip(0, cell.shape[1] - 1)]
