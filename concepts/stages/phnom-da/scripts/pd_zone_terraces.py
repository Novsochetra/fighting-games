"""The Brick Terraces' own art, into `assets/backdrops/phnom-da/terraces/`; `--look out.png` also lays
the pieces named on one sheet at 3x.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 concepts/stages/phnom-da/scripts/pd_zone_terraces.py [vaults backs stones smalls] [--look out.png]
"""
import sys

from PIL import Image

from pd_art import BACKDROPS
from pd_hill_kit import indexed
from pd_zone_terraces_back import BACKS
from pd_zone_terraces_bamboo import STAGES
from pd_zone_terraces_camp import pail
from pd_zone_terraces_deck import hoist_head, hoist_wall
from pd_zone_terraces_door import DOOR
from pd_zone_terraces_heap import HEAP
from pd_zone_terraces_hollow import HOLLOW
from pd_zone_terraces_small import smalls
from pd_zone_terraces_stone import STONES
from pd_zone_terraces_vaults import VAULTS
from pd_zone_terraces_wreck import WRECK

OUT = BACKDROPS / 'terraces'


def vaults():
    return {f'vault-{name}': make().picture() for name, make in VAULTS.items()} | {'hoist-wall': hoist_wall(), 'hoist-head': hoist_head()}


def backs():
    return {name: make() for name, make in BACKS.items()}


def stones():
    return {name: make() for name, make in (STONES | STAGES | DOOR | HEAP | HOLLOW | WRECK | {'pail': pail}).items()}


PARTS = dict(vaults=vaults, backs=backs, stones=stones, smalls=smalls)


def sheet(pictures, path, scale=3):
    width = max(each.width for each in pictures) + 8
    height = sum(each.height + 8 for each in pictures)
    page = Image.new('RGBA', (width, height), (176, 190, 180, 255))
    top = 4
    for each in pictures:
        page.alpha_composite(each.convert('RGBA'), (4, top))
        top += each.height + 8
    page.resize((width * scale, height * scale), 0).save(path)


def main(words):
    look = words[words.index('--look') + 1] if '--look' in words else None
    wanted = [word for word in words if word in PARTS] or list(PARTS)
    OUT.mkdir(exist_ok=True)
    made = {name: picture for part in wanted for name, picture in PARTS[part]().items()}
    for name, picture in made.items():
        hard = set(picture.convert('RGBA').getchannel('A').get_flattened_data()) <= {0, 255}
        (indexed(picture) if hard else picture).save(OUT / f'{name}.png', optimize=True)
    if look:
        sheet(list(made.values()), look)


if __name__ == '__main__':
    main(sys.argv[1:])
