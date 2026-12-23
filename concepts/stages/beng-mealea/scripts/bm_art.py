"""The one import of every Beng Mealea art script.

    from bm_art import halved, onto, outlined, palette_of, pieces, save, snapped, without_black
    from bm_inks import OUTLINE

    cart = pieces(snapped('hide-field'))[2][1]
    cover = without_black(halved(cart), OUTLINE['field'])
    cover = outlined(onto(cover, palette_of([cover], 15)), OUTLINE['field'])
    save(cover, 'backdrops/beng-mealea/dress/cover-cart.png', 16)

The order is always: snap, cut, size, light and haze, one fold, outline, save. Runs on the ComfyUI
python and on `~/flux3-env/bin/python`.
"""
from bm_glow import (  # noqa: F401
    black_fx, dissolved, dithered, dithered_alpha, halo, light, pool, relit, rounded, shadowed, shaft,
)
from bm_light import graded, olive_leaves, rimmed, toward, without_black, without_purple  # noqa: F401
from bm_pieces import labelled, onto, palette_of, pieces, trimmed, without_specks  # noqa: F401
from bm_save import BACKDROPS, GAME, home_of, laid, problems_of, save, sheet, sliced_edges  # noqa: F401
from bm_size import (  # noqa: F401
    doubled, even_width, fitted, framed, halved, hemmed, outlined, repeat_cut, shrunk,
)
from bm_source import cleared, painting, raw_path, snapped  # noqa: F401
