"""The flood before and behind the road, one picture a look (pd_water_looks.py), into
`assets/backdrops/phnom-da/fx/`:

    water-<look>    512 wide: every strip (pd_water_strips, pd_water_edges), one under another, then the
                    marks (pd_water_marks); `src/render/scene/flood/water-sheet.js` says where each lies, and
                    running this prints the same table
    flood-mirror    512 x 28, only its alpha is used: what is taken away of the mirrored scene, so that
                    level strokes of it are left, fewer and fainter with depth
    flood-wet       512 x 10, laid over a wall just above the water: dark, ragged on top; its last row
                    is the one over the line
    flood-0..3      512 x 104, the cave's water in one picture, for the hoist that brings it up

    ~/flux3-env/bin/python pd_water.py [folder to write to instead]
"""
import sys
from pathlib import Path

import numpy as np

import pd_water_currents as currents
import pd_water_edges as edges
import pd_water_strips as strips
from pd_art import save
from pd_fx_tools import long_runs, picture, wavy
from pd_water_looks import LOOKS
from pd_water_marks import dyed, marks, torrent

WIDTH = strips.WIDTH
WET = (22, 21, 20)
LOOPED = {'silk': (currents.silk, 6), 'glints': (currents.glints, 4), 'crest': (edges.crest, 4),
          'froth': (edges.froth, 4), 'back': (edges.back, 4)}
STILL = {'body': strips.body, 'behind': strips.behind, 'plume': strips.plume, 'things': strips.things,
         'wavelet': edges.wavelet}


def strips_of(look):
    found = {name: [draw(look)] for name, draw in STILL.items()}
    found.update({name: [draw(look, frame, frames) for frame in range(frames)] for name, (draw, frames) in LOOPED.items()})
    waves = [dyed(frame, look) for frame in torrent()]
    found['rush'] = [np.concatenate(waves[i : i + 2], axis=1) for i in range(0, len(waves), 2)]

    return found


def packed(look):
    """One picture of it all, and where everything lies: strips by their first row, marks by corner."""
    table, rows, top = {}, [], 0
    for name, frames in strips_of(look).items():
        table[name] = (top, len(frames[0]), len(frames))
        rows += frames
        top += len(frames[0]) * len(frames)

    for name, frames in marks().items():
        height, width = frames[0].shape[:2]
        across = np.zeros((height, WIDTH, 4))
        lines = [across.copy() for _ in range(-(-width * len(frames) // (WIDTH // width * width)))]
        for i, frame in enumerate(frames):
            line, column = divmod(i, WIDTH // width)
            lines[line][:, column * width : (column + 1) * width] = dyed(frame, look)

        table[name] = (top, width, height, len(frames))
        rows += lines
        top += height * len(lines)

    return np.concatenate(rows), table


def wet(height=10):
    """Dark where the water has just been, its edge the ragged one a ripple leaves."""
    out = np.zeros((height, WIDTH, 4))
    out[..., :3] = WET
    up = height - 1 - np.arange(height)[:, None]
    reach = np.round(4.6 + wavy((1, WIDTH), 16, 1, 7) * 2.6 + wavy((1, WIDTH), 6, 1, 8) * 0.8)
    out[..., 3] = np.where(up < reach, np.interp(up, [0, 2, 5, 9], [140, 112, 78, 50]), 0)

    return out


def mirror(height=28):
    """Whole but for a few gaps in the first rows, then ever fewer level strokes, longer and fainter."""
    down = np.arange(height)[:, None]
    lie = wavy((height, WIDTH), 24, 0.6, 31) + 0.55 * wavy((height, WIDTH), 70, 1.6, 32)
    bar = np.interp(down, [0, 3, 9, 18, 27], [-1.5, -0.75, -0.25, 0.25, 0.8])
    left = np.interp(down, [0, 6, 14, 27], [255, 232, 176, 84]) * long_runs(lie > bar, 5)

    return np.dstack([np.full((height, WIDTH, 3), 255.0), 255 - left])


def whole(look, frame):
    """The water as the engine lays it, in one picture whose line is row 8."""
    out = np.zeros((104, WIDTH, 4))
    out[8:] = strips.body(look)[:96]
    out[8:, :, 3] = 255
    for strip, top in ((strips.plume(look), 8), (currents.silk(look, frame, 4), 8), (currents.glints(look, frame), 8),
                       (edges.crest(look, frame), 8 - strips.OVER)):
        seen = strip[..., 3] > 0
        out[top : top + len(strip)][seen] = strip[seen]

    return out


def build(folder='fx'):
    out = {'flood-wet': wet(), 'flood-mirror': mirror()}
    out.update({f'flood-{frame}': whole(LOOKS['cave'], frame) for frame in range(4)})
    for name, look in LOOKS.items():
        out[f'water-{name}'], table = packed(look)

    for name, pixels in out.items():
        save(picture(pixels), f'{folder}/{name}.png')

    return table


if __name__ == '__main__':
    for name, place in build(*(str(Path(folder).resolve()) for folder in sys.argv[1:])).items():
        print(f'  {name}: {list(place)},')
