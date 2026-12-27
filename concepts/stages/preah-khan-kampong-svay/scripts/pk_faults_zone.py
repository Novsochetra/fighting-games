"""A zone's strips as arrays, and what of them a player ever sees."""
import json
from pathlib import Path

import numpy as np
from PIL import Image

from pk_faults_layer import Layer
from pk_faults_lib import GAME, SCREEN, luma, overlap, rgb_of, shows, solid_of


class Zone:
    """a zone's strips: the ground (`rgb`, `solid`, `seen`), its layers and the screens a player has of it"""

    def __init__(self, folder, name):
        self.folder = Path(folder)
        self.name = name
        self.data = json.loads((self.folder / f'{name}.json').read_text())
        self.pieces = self.data['pieces']
        self.left, self.top = self.data['ground']['from'], 0
        self.rgb = rgb_of(self.folder / f'{name}-ground.png')[: SCREEN[1]]
        self.solid = solid_of(self.rgb)
        self.light = luma(self.rgb)
        self.screens = list(self._screens())
        self.seen = self._seen_ground()
        self.owner = self._owners()
        self.layers = [Layer(self, layer) for layer in self.data['layers']]

    def _screens(self):
        for i, shots in enumerate(self.data['screens']):
            plain = rgb_of(self.folder / f'{self.name}-all-{i}.png')
            played = rgb_of(self.folder / f'{self.name}-seen-{i}.png')
            for j, (camera, places) in enumerate(zip(shots['cameras'], shots['places'])):
                columns = slice(j * SCREEN[0], (j + 1) * SCREEN[0])
                yield {'camera': camera, 'places': places, 'plain': plain[:, columns], 'played': played[:, columns]}

    def _seen_ground(self):
        """the share of the screens a pixel is on that show it, not hidden by what hangs before it"""
        shown, shot = np.zeros(self.solid.shape), np.zeros(self.solid.shape)
        for screen in self.screens:
            start = screen['camera'] - self.left
            part = self.rgb[:, start : start + SCREEN[0]]
            shown[:, start : start + SCREEN[0]] += shows(part, screen['plain'][:, : part.shape[1]])
            shot[:, start : start + SCREEN[0]] += 1
        return np.where(shot > 0, shown / np.maximum(shot, 1), 0) * self.solid

    def _owners(self):
        """which piece each pixel of the ground is of, by its place in the list and one; 0 is the ground's own stone"""
        owner = np.zeros(self.solid.shape, dtype=np.int16)
        for kind in ('dress', 'thing'):
            for i, piece in enumerate(self.pieces):
                shown, at = self.shown(piece) if piece['kind'] == kind else (None, None)
                if shown is not None:
                    owner[at[1] : at[1] + shown.shape[0], at[0] : at[0] + shown.shape[1]][shown] = i + 1
        return owner

    def shown(self, piece):
        """a piece's own pixels cut to the strip, only the ones that are seen there, and where they lie"""
        art = art_of(piece)
        x0, y0 = piece['left'] - self.left, piece['top']
        left, top = max(0, -x0), max(0, -y0)
        right, bottom = min(art.shape[1], self.solid.shape[1] - x0), min(art.shape[0], self.solid.shape[0] - y0)
        if right - left < 4 or bottom - top < 4:
            return None, None
        part = art[top:bottom, left:right]
        ground = self.rgb[y0 + top : y0 + bottom, x0 + left : x0 + right]
        finer = piece.get('part') and piece['part'][2] != piece['width']
        seen = np.ones(ground.shape[:2], bool) if finer else shows(part[:, :, :3].astype(np.int16), ground)
        return (part[:, :, 3] > 0) & seen, (x0 + left, y0 + top)

    def one_piece(self, first, second):
        """the piece two boxes are both mostly of, if there is one"""
        names = []
        for x0, y0, x1, y1 in (first, second):
            owners = self.owner[max(0, y0) : y1, max(0, x0) : x1]
            owners = owners[self.solid[max(0, y0) : y1, max(0, x0) : x1]]
            names.append(int(np.bincount(owners).argmax()) if owners.size else -1)
        return self.pieces[names[0] - 1] if names[0] == names[1] and names[0] > 0 else None

    def named_at(self, box):
        """the pieces of dressing over a box of the ground, the ones that fit it best first"""
        placed = (box[0] + self.left, box[1], box[2] + self.left, box[3])
        found = {}
        for piece in self.pieces:
            share = overlap(placed, box_of(piece))
            if share:
                found[piece['name']] = max(share, found.get(piece['name'], 0))
        return sorted(found, key=found.get, reverse=True)[:3]


def art_of(piece):
    """a piece's picture, or the part of its sheet it is cut from, at the size it has on the road"""
    art = Image.open(GAME / piece['file']).convert('RGBA')
    x, y, width, height = piece.get('part') or (0, 0, *art.size)
    size = (round(piece['width']), round(piece['height']))
    return np.asarray(art.crop((x, y, x + width, y + height)).resize(size, Image.NEAREST))


def box_of(piece):
    return (piece['left'], piece['top'], piece['left'] + piece['width'], piece['top'] + piece['height'])


class Fall(Zone):
    """the ride down out of the wall as a zone of its own: one picture, with no pieces or layers to tell apart"""

    def __init__(self, folder, name='fall', edge=(216, 900)):
        self.folder, self.name = Path(folder), name
        wall = json.loads((self.folder / 'wall.json').read_text())
        self.left = wall['reach']['to'] - SCREEN[0]
        self.top, bottom = edge
        self.rgb = rgb_of(self.folder / f'{name}-all.png')[self.top : bottom]
        self.solid = solid_of(self.rgb)
        self.light = luma(self.rgb)
        self.seen = np.ones(self.solid.shape)
        self.owner = np.zeros(self.solid.shape, dtype=np.int16)
        self.data = {'reach': {'from': self.left, 'to': self.left + SCREEN[0]}}
        self.pieces, self.screens, self.layers = [], [], []
