"""Beng Mealea's end door, the last standing gate on the court's right shoulder (bm_scene_sanctuary_gate.py),
set on the sprites' own pixels, two to one of the scene's, and written with its turned-round twin to
assets/sprites/props/doors/. Prints the numbers doors.js needs.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bm_door.py
"""
import sys
from pathlib import Path

from PIL import ImageOps

from bm_art import doubled
from bm_scene_sanctuary_gate import gate, numbers

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3] / 'tools'))
import side_doors  # noqa: E402

if __name__ == '__main__':
    sprite = doubled(gate())
    side_doors.save(sprite, side_doors.OUT / 'beng-mealea.png')
    side_doors.save(ImageOps.mirror(sprite), side_doors.OUT / 'beng-mealea-out.png')
    print('beng-mealea', numbers())
