"""Cut the Preah Vihear Krea paintings to Steel & Dust's sizes.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 export_game.py <game folder>

reads the paintings from ~/ComfyUI-Shared/output/preah-vihear (they stay off the repository) and
writes, under the game folder, assets/backdrops/preah-vihear/: the three sky plates, each walking
zone's far, middle, near and front layers, a tile kit atlas a zone (`kit-<kit>.png`), the set
pieces and dressing laid on the tiles (`dress/`), and the tall strips the two rides scroll past
with the basket and the scaffold's deck that carry the heroes. The `*-fix` redos are used
over the pictures they replace, and `pv-life-cloth` never. Every layer is checked for a piece
sliced by its edge, and the numbers the game's data needs are printed at the end.
"""
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import backdrops  # noqa: E402
import causeway_pieces  # noqa: E402
import dressing  # noqa: E402
import foot_stems  # noqa: E402
import pieces  # noqa: E402
import rides  # noqa: E402
import stairs_body  # noqa: E402
import tiles  # noqa: E402
from pv_cut import colour_count, sliced_edges  # noqa: E402

GAME = Path(sys.argv[1]).resolve()
BACKDROP = GAME / 'assets/backdrops/preah-vihear'
NOTES = []


def save(image, path, allow=('left', 'right', 'top', 'bottom')):
    path.parent.mkdir(parents=True, exist_ok=True)
    image.save(path)
    sliced = sliced_edges(image, allow) if image.mode == 'RGBA' else []
    print(f'{path.relative_to(GAME)} {image.size} {colour_count(image)} colours', 'SLICED' if sliced else '')
    for box, sides in sliced:
        print('   touches', sides, 'at', box)


def write_backdrops():
    for name, image in backdrops.skies().items():
        save(image, BACKDROP / f'{name}.png')
    for name, image in backdrops.layers().items():
        save(image, BACKDROP / f'{name}.png', allow=('bottom',) if name.endswith('front') else ('left', 'right', 'bottom'))
        NOTES.append(f'{name}.png {image.size}')
    shutil.copy(GAME / 'assets/backdrops/tonle-sap/glow-halo.png', BACKDROP / 'glow-halo.png')


def write_tiles():
    kits = tiles.kits()
    for name, atlas in kits.items():
        save(atlas, BACKDROP / f'kit-{name}.png')
        NOTES.append(f'kit-{name}.png {tiles.KIT_OPTIONS[name]}')
    for name, image in {**dressing.pieces(), **pieces.pieces(), **causeway_pieces.pieces(), **stairs_body.pieces(), **foot_stems.pieces()}.items():
        save(image, BACKDROP / f'dress/{name}.png', allow=())
        NOTES.append(f'dress/{name}.png {image.size}')
    for name, (image, walk) in causeway_pieces.decks().items():
        save(image, BACKDROP / f'decks/{name}.png', allow=())
        NOTES.append(f'decks/{name}.png {image.size} walk row {walk}')


def write_rides():
    for name, image in rides.strips().items():
        save(image, BACKDROP / f'{name}.png')
        NOTES.append(f'{name}.png {image.size}')


if __name__ == '__main__':
    write_backdrops()
    write_tiles()
    write_rides()
    print('\n'.join(['', *NOTES]))
