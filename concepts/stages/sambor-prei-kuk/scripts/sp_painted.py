"""What Sambor Prei Kuk's cutters take from the shared one (`painted-animals/painted_animals.py`): animals cut from the
paintings of any mission. A script here never draws a creature."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'painted-animals'))
from by_hand import by_hand  # noqa: E402, F401
from painted_animals import FLIP, animal, biggest, far_birds, nudged, packed, smaller, swung, toned, trimmed  # noqa: E402, F401

from sp_art import save  # noqa: E402
from sp_dress_kit import FOLDER  # noqa: E402


def frames(name, pictures):
    return {f'{name}-{i}': picture for i, picture in enumerate(pictures)}


def written(made):
    for name, picture in made.items():
        save(picture, f'{FOLDER}/{name}.png')
        print(name, *picture.size)
