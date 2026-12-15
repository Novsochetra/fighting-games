"""Write only Koh Ker's dressing cut from the tile kits into Steel & Dust (mission 17).

    python3 export_kit_dress.py <game folder>

cuts every dressing piece, deck and back texture made from the game's own kit atlases, or drawn in
their stone (kk_under, kk_stairs, kk_fronts_edges, kk_wall_pieces, kk_wall_insets, kk_ride_pieces,
kk_layers), from the kits in the game folder, and writes those that changed there: run it after
export_kits.py, so the dressing follows the kits. It reads no painting, so it runs on a computer
that has none of them. The shaft's
lips and corners are cut from the kits too but stand on the painted shaft walls, so they stay with
those (kk_ride_art.py).
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
# first: the dressing modules put Preah Vihear's scripts ahead on the path, and it has a ramps.py
from export_kits import save  # noqa: E402
import kk_fronts_edges  # noqa: E402
import kk_layers  # noqa: E402
import kk_ride_pieces  # noqa: E402
import kk_stairs  # noqa: E402
import kk_under  # noqa: E402
import kk_wall_insets  # noqa: E402
import kk_wall_pieces  # noqa: E402


def stairs():
    return {
        'tier-stair': kk_stairs.stair('kk-tier', 4, 16, 16, 2), 'top-stair': kk_stairs.stair('kk-top', 6, 16, 8, 4),
        **{f'{kit}-nose-{side}': kk_stairs.nose(f'kk-{name}', side, root=kit == 'rd')
           for kit, name in (('rd', 'road'), ('tier', 'tier'), ('top', 'top'), ('moat', 'moat')) for side in 'lr'},
        'moat-stepcap': kk_stairs.step_cap('kk-moat'),
    }


def walls(dress):
    return {
        'gully-back': kk_wall_pieces.gully_back(), 'gully-back-end': kk_wall_pieces.gully_back(22, 20, rooted=False),
        'top-dentils': kk_wall_pieces.dentils('kk-top'), 'tier-dentils': kk_wall_pieces.dentils('kk-tier'),
        'top-drain': kk_wall_pieces.drain(kk_under.stone('kk-top', 0.8)),
        'top-niche-nest': kk_wall_pieces.nest_niche(dress),
        'tier-socket-a': kk_wall_insets.socket('kk-moat', 1), 'tier-socket-b': kk_wall_insets.socket('kk-moat', 2),
        'top-socket': kk_wall_insets.dark_socket(1),
    }


def kit_dress(backdrop):
    # the pieces read their kits from kk_under.KITS, which the caller points at this backdrop's
    dress = {**kk_under.pieces(), **stairs(), **kk_fronts_edges.edges(), **walls(backdrop / 'dress')}

    return {
        **{f'dress/{name}': piece for name, piece in dress.items()},
        'decks/kkRoofSlab': kk_stairs.roof_slab('kk-tier', 80),
        'ride-moat-base': kk_ride_pieces.moat_base(),
        **kk_layers.back_textures(kk_under.KITS),
    }


def same(path, piece):
    if not path.exists():
        return False

    shipped = Image.open(path).convert('RGBA')

    return shipped.size == piece.size and np.array_equal(np.asarray(shipped), np.asarray(piece.convert('RGBA')))


def backdrop_of(game):
    return Path(game).resolve() / 'assets/backdrops/koh-ker'


def write_kit_dress(game):
    # a piece the kits leave as it was is not written again, so only what changed shows in a diff
    backdrop = backdrop_of(game)
    for name, piece in kit_dress(backdrop).items():
        if not same(backdrop / f'{name}.png', piece):
            save(piece, backdrop / f'{name}.png')


if __name__ == '__main__':
    kk_under.KITS = backdrop_of(sys.argv[1])
    write_kit_dress(sys.argv[1])
