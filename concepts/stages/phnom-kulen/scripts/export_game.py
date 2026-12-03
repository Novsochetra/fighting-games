"""Cut the Phnom Kulen Krea paintings to Steel & Dust's sizes.

    python3 export_game.py <game folder> [<paintings folder>]

reads round 1 (`back`, `climb-back`), batch 2 (`k2-…`) and the retries (`k3-…`) from the paintings
folder (default ~/ComfyUI-Shared/output/phnom-kulen; they stay off the repository) and writes, under
the game folder: assets/backdrops/phnom-kulen/ (the dawn plate, the trail ground with its cliff and
deep earth, a near and a front layer for each zone and the glow halo), assets/sprites/lake/ (the
breakables, the stake barricade and the bridge planks, one world pixel a pixel),
assets/sprites/platforms/ (bamboo, logdeck, brickslab) and assets/sprites/props/ (the stockade gate
whole and smashed). It is dawn, so nothing is tinted toward night; the hero's green is his alone.
Every layer is checked for a piece sliced by its edge, and the numbers the game's data needs are
printed at the end.
"""
import re
import shutil
import subprocess
import sys
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from kulen_cut import ROOT, colour_count, sliced_edges  # noqa: E402
import kulen_backdrops  # noqa: E402
import kulen_extras  # noqa: E402
import kulen_sprites  # noqa: E402

GAME = Path(sys.argv[1]).resolve()
PAINTINGS = Path(sys.argv[2]) if len(sys.argv) > 2 else Path.home() / 'ComfyUI-Shared/output/phnom-kulen'
BACKDROP = GAME / 'assets/backdrops/phnom-kulen'
SPRITES = GAME / 'assets/sprites'
NOTES = []


def painting(name):
    return Image.open(PAINTINGS / f'{name}_00001_.png').convert('RGB')


def theme_colour(name):
    # a colour of the mission's own theme, read from the game so the art and the game never differ
    theme = (GAME / 'src/art/painted-themes/phnom-kulen.js').read_text()
    hex_colour = re.search(rf"{name}: '#([0-9a-f]{{6}})'", theme).group(1)

    return tuple(int(hex_colour[i:i + 2], 16) for i in (0, 2, 4))


def save(image, path, allow=()):
    path.parent.mkdir(parents=True, exist_ok=True)
    image.save(path)
    sliced = sliced_edges(image, allow) if image.mode == 'RGBA' else []
    print(f'{path.relative_to(GAME)} {image.size} {colour_count(image)} colours', 'SLICED' if sliced else '')
    for box, sides in sliced:
        print('   touches', sides, 'at', box)


def note(text):
    NOTES.append(text)


def write_ground():
    ground, top = kulen_backdrops.ground(painting('k2-ground-trail'))
    save(ground, BACKDROP / 'ground.png', allow=('left', 'right', 'bottom', 'top'))

    road_body = ROOT / 'tools/road_body.py'
    deep_from = kulen_backdrops.DEEP_FROM
    subprocess.run(
        [sys.executable, road_body, 'earth', BACKDROP / 'ground.png', BACKDROP / 'deep.png', str(top), str(deep_from), str(kulen_backdrops.DEEP_BAND)],
        check=True,
    )

    painting_layers = ROOT / 'tools/painting_layers.py'
    subprocess.run([sys.executable, painting_layers, 'face', BACKDROP / 'ground.png', BACKDROP / 'cliff.png', str(top), '40'], check=True)

    for name in ('deep', 'cliff'):
        image = Image.open(BACKDROP / f'{name}.png')
        print(f'{name}.png {image.size} {colour_count(image)} colours')

    note(f'ground.png groundTop {top}, deep from {deep_from}')
    gully = kulen_backdrops.gully(Image.open(BACKDROP / 'ground.png'), top, theme_colour('mist'))
    save(gully, BACKDROP / 'gully.png', ('left', 'right', 'top', 'bottom'))


def write_layers():
    back = kulen_backdrops.back(painting('back'))
    save(back, BACKDROP / 'back.png')

    for name, (image, allow, offset) in kulen_backdrops.layers(painting).items():
        save(image, BACKDROP / f'{name}.png', allow)
        note(f'{name}.png {image.size}' + (f' offsetY {offset}' if offset is not None else ''))

    shutil.copy(GAME / 'assets/backdrops/tonle-sap/glow-halo.png', BACKDROP / 'glow-halo.png')


def write_sprites():
    for path, image, numbers in kulen_sprites.sprites(painting):
        save(image, SPRITES / path, allow=('left', 'right', 'top', 'bottom'))
        if numbers:
            note(f'{path} {image.size} {numbers}')


def write_extras():
    painting_layers = ROOT / 'tools/painting_layers.py'
    for scene, (tile, top) in kulen_extras.zone_grounds(painting).items():
        save(tile, BACKDROP / f'ground-{scene}.png', allow=('left', 'right', 'bottom', 'top'))
        note(f'ground-{scene}.png {tile.size} top {top}')
        if scene in kulen_extras.ZONE_FACES:
            face = [BACKDROP / f'ground-{scene}.png', BACKDROP / f'cliff-{scene}.png', str(top), '40']
            subprocess.run([sys.executable, painting_layers, 'face', *face], check=True)
            note(f'cliff-{scene}.png {Image.open(BACKDROP / f"cliff-{scene}.png").size}')

    sprite, feet = kulen_extras.dam(painting)
    save(sprite, SPRITES / 'props/kulen-dam.png', allow=('left', 'right', 'bottom', 'top'))
    note(f'props/kulen-dam.png {sprite.size} {feet}')

    for name in ('boulder', 'shards'):
        brown = Image.open(GAME / f'assets/sprites/fx/{name}.png')
        save(kulen_extras.stone(brown), GAME / f'assets/sprites/fx/stone{name.capitalize()}.png', ('left', 'right', 'top', 'bottom'))

    frames, place = kulen_extras.falls_frames(painting)
    save(frames, BACKDROP / 'climb-falls.png', allow=('left', 'right', 'bottom', 'top'))
    note(f'climb-falls.png {frames.size} {place}')


if __name__ == '__main__':
    write_layers()
    write_extras()
    write_ground()
    write_sprites()
    print('\n'.join(['', *NOTES]))
