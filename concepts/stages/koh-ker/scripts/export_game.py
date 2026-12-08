"""Write the Koh Ker art into Steel & Dust (mission 17).

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 export_game.py <game folder>

reads the Krea paintings from ~/ComfyUI-Shared/output/koh-ker (kept off the repository) and writes
assets/backdrops/koh-ker/: the sky plates and the zones' layers (kk_layers.py), the four tile kits
(kk_kits.py), and the dressing, covers, tells, set pieces and decks the designer cut into
../out/ (kk_dress.py, kk_setpieces.py, kk_decks.py) as they are. The doors come from
tools/side_doors.py --own.
"""
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kk_kits  # noqa: E402
import kk_layers  # noqa: E402
import kk_life  # noqa: E402
import kk_rides  # noqa: E402
from kk_cut import colour_count  # noqa: E402

OUT = Path(__file__).resolve().parent.parent / 'out'


def save(image, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    image.save(path)
    print(path.name, image.size, colour_count(image), 'colours')


def copy_cut(folder, target):
    target.mkdir(parents=True, exist_ok=True)
    for picture in sorted((OUT / folder).glob('*.png')):
        shutil.copy(picture, target / picture.name)


def main(game):
    backdrop = Path(game).resolve() / 'assets/backdrops/koh-ker'
    pictures = {**kk_layers.skies(), **kk_layers.layers(), **kk_layers.high_layers(), **kk_layers.tier_layers(), **kk_layers.back_textures(), **kk_layers.fronts(), **kk_rides.rides()}
    for name, image in pictures.items():
        save(image, backdrop / f'{name}.png')
    for name, atlas in kk_kits.kits().items():
        save(atlas, backdrop / f'kit-{name}.png')
    copy_cut('dress', backdrop / 'dress')
    for name, image in {**kk_life.flames(), **kk_life.life(), 'giant-tree': kk_layers.giant_tree()}.items():
        save(image, backdrop / f'dress/{name}.png')
    copy_cut('decks', backdrop / 'decks')
    shutil.copy(Path(game).resolve() / 'assets/backdrops/tonle-sap/glow-halo.png', backdrop / 'glow-halo.png')


if __name__ == '__main__':
    main(sys.argv[1])
