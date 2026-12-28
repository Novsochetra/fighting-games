"""Writes the scenery layers of the gallery, the yard, the heart and the sanctuary into the game.

    python bc_layers_temple.py [skies] [gallery] [yard] [heart] [sanctuary] [fronts]
"""
import importlib
import sys

from bc_layers_temple_kit import written

PARTS = {
    'skies': ['skies'], 'gallery': ['gallery', 'gallery_court'], 'yard': ['yard'], 'heart': ['heart'],
    'sanctuary': ['sanctuary'], 'fronts': ['fronts'],
}

for part in sys.argv[1:] or PARTS:
    for module in PARTS[part]:
        written(importlib.import_module(f'bc_layers_temple_{module}').layers())
