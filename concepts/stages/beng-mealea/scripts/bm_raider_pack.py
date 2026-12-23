"""Packs the three raiders' sheets into what tools/pack_enemy_sheets.py makes of them all, only tighter
(bm_raider_nest.py), and leaves the others alone: that tool writes the atlas anew and with it the hand-made aliases
of the recoloured raiders.

    <python> bm_raider_pack.py [names]    # Node on the path: the frame sizes come from the game's own table
"""
import subprocess
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / 'tools'))
from pack_enemy_sheets import ATLAS, PACKED, SHEETS, module_text, read_sprites  # noqa: E402
from sheet_packing import blank, cut_frames, save_like, unique_pieces  # noqa: E402

from bm_raider_nest import nest  # noqa: E402

OURS = ('vaulter', 'sawyer', 'thornman')


def packed(sheet, wide, high, path):
    """Writes the packed sheet and hands back its atlas and the megabytes it takes unpacked."""
    pieces, frames = unique_pieces(sheet, cut_frames(sheet, wide, high))
    whole, spots = nest(sheet, pieces, blank)
    save_like(whole, sheet, path)
    atlas = [[[*spots[piece], *pieces[piece].size, left, top] for piece, left, top in row] for row in frames]

    return atlas, whole.width * whole.height * 4 / 2**20


def main():
    written, wanted = [], sys.argv[1:] or OURS
    for name, file, wide, high in read_sprites():
        if name not in OURS or name not in wanted:
            continue

        atlas, megabytes = packed(Image.open(f'{SHEETS}/{file}'), wide, high, f'{PACKED}/{file}')
        written.append(f'{ATLAS}/{name}.js')
        Path(written[-1]).write_text(module_text(file, atlas))
        print(f'{name}: {megabytes:.3f} MB', flush=True)

    subprocess.run(['npx', 'prettier', '--write', '--log-level', 'warn', *written], cwd=ROOT, check=True)


if __name__ == '__main__':
    main()
