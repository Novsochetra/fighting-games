"""Write only the Koh Ker tile kits into Steel & Dust (mission 17).

    python3 export_kits.py <game folder> [kk-road kk-moat …]

writes assets/backdrops/koh-ker/kit-<kit>.png from kk_kits.kits(), all four or those named, and
nothing else: export_game.py writes every piece of art, and some of their paintings may not be on
this computer.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kk_kits  # noqa: E402
from kk_cut import colour_count  # noqa: E402


def save(image, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    image.save(path)
    print(path.name, image.size, colour_count(image), 'colours')


def write_kits(game, names=None):
    backdrop = Path(game).resolve() / 'assets/backdrops/koh-ker'
    for name, atlas in kk_kits.kits(names).items():
        save(atlas, backdrop / f'kit-{name}.png')


if __name__ == '__main__':
    write_kits(sys.argv[1], sys.argv[2:] or None)
