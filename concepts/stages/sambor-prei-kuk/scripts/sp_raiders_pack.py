"""Packs the three raiders' sheets alone, as tools/pack_enemy_sheets.py packs every sheet, so the other
raiders' packed sheets and the table of pieces they share (atlas/index.js) stay as they are:

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_raiders_pack.py
"""
import subprocess
import sys
from pathlib import Path

from PIL import Image

from sp_raiders_paths import REPO

sys.path.insert(0, str(REPO / 'tools'))

from pack_enemy_sheets import ATLAS, PACKED, SHEETS, module_text, read_sprites  # noqa: E402
from sheet_packing import pack_sheet  # noqa: E402

RAIDERS = ('hodman', 'shorer', 'hauler')


def main():
    written = []
    for name, file, width, height in read_sprites():
        if name not in RAIDERS:
            continue

        sheet = Image.open(Path(SHEETS) / file)
        atlas, (_, packed) = pack_sheet(sheet, width, height, str(Path(PACKED) / file))
        path = Path(ATLAS) / f'{name}.js'
        path.write_text(module_text(file, atlas))
        written.append(str(path))
        print(f'{file} {packed * 4 / 2 ** 20:.2f} MB')

    subprocess.run(['npx', 'prettier', '--write', '--log-level', 'warn', *written], cwd=REPO, check=True)


if __name__ == '__main__':
    main()
