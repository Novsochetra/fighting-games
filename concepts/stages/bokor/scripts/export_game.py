"""Cut the Bokor Krea paintings to Steel & Dust's sizes.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 export_game.py <game folder>

reads the paintings from ~/ComfyUI-Shared/output/bokor (they stay off the repository) and writes,
under the game folder, assets/backdrops/bokor/: the sky plates, each zone's far, middle, near and
front layers, the fog layers and the lamp halo, a tile kit atlas a zone (`kit-<kit>.png`), the set
pieces and dressing laid on the tiles (`dress/`), the decks, and the two rides' carriers and the
tall strips they scroll past. Every layer is checked for a piece sliced by its edge, and the
numbers the game's data needs are printed at the end.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bk_cut  # noqa: E402,F401
import bk_backdrops  # noqa: E402
import bk_backs  # noqa: E402
import bk_breakables  # noqa: E402
import bk_dress  # noqa: E402
import bk_fx  # noqa: E402
import bk_kits  # noqa: E402
import bk_lights  # noqa: E402
import bk_rides  # noqa: E402
from bk_cut import colour_count, sliced_edges  # noqa: E402

GAME = Path(sys.argv[1]).resolve()
BACKDROP = GAME / 'assets/backdrops/bokor'
NOTES = []


def save(image, path, allow=('left', 'right', 'top', 'bottom')):
    path.parent.mkdir(parents=True, exist_ok=True)
    image.save(path, optimize=True)
    sliced = sliced_edges(image, allow) if image.mode == 'RGBA' else []
    print(f'{path.relative_to(GAME)} {image.size} {colour_count(image)} colours', 'SLICED' if sliced else '')
    NOTES.append(f'{path.relative_to(GAME)} {image.size}')


def write_backdrops():
    for name, image in bk_backdrops.skies().items():
        save(image, BACKDROP / f'{name}.png')

    for name, image in bk_backdrops.layers().items():
        save(image, BACKDROP / f'{name}.png', allow=('bottom',) if name.endswith('front') else ('left', 'right', 'bottom'))

    for name, image in bk_fx.fog().items():
        save(image, BACKDROP / f'{name}.png')

    save(bk_fx.halo(), BACKDROP / 'glow-halo.png')


def write_tiles():
    for name, atlas in bk_kits.kits().items():
        save(atlas, BACKDROP / f'kit-{name}.png')

    for name, image in bk_dress.pieces().items():
        save(image, BACKDROP / f'dress/{name}.png', allow=())

    for name, image in bk_backs.textures().items():
        save(image, BACKDROP / f'{name}.png', allow=())

    for name, (image, walk) in bk_dress.decks().items():
        save(image, BACKDROP / f'decks/{name}.png', allow=())
        NOTES.append(f'   walk row {walk}')


def write_breakables():
    save(bk_breakables.sheet(), GAME / 'assets/sprites/lake/bokor-breakables.png', allow=())


def write_fx():
    for name, image in bk_lights.fx().items():
        save(image, BACKDROP / f'fx/{name}.png', allow=('left', 'right', 'bottom'))

    save(bk_lights.halo(48, (255, 168, 84), peak=0.55), BACKDROP / 'glow-halo.png')


def write_rides():
    for name, image in bk_rides.strips().items():
        save(image, BACKDROP / f'{name}.png')


if __name__ == '__main__':
    parts = sys.argv[2:] or ['backdrops', 'tiles', 'rides', 'breakables', 'fx']
    writers = {'backdrops': write_backdrops, 'tiles': write_tiles, 'rides': write_rides, 'breakables': write_breakables, 'fx': write_fx}
    for part in parts:
        writers[part]()

    print('\n'.join(['', *NOTES]))
