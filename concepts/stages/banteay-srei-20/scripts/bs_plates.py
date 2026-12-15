"""The five dawn skies, one a zone, as the game's sky plates: 504 x 216, RGB, the painting scaled by
504 / 1568 (exactly 216 rows) and folded to a few dozen colours so they sit with the pixel art.

    back-first-light  Moat Causeway   teal, one red band, sugar palms on the plain
    back-red-dawn     Gate Wall       the sun's glow on the right over the rice
    back-smoke        Burning Galleries   a ceiling of soot and orange
    back-sunrise      Library Terraces    clear gold rice to the horizon
    back-court        Sanctuary Court     the sun's disc right of the middle, smoke trails
"""
from PIL import Image

from bs_art import fold, graded, save

PLATES = {
    'back-first-light': ('bs-sky-first-light', {}),
    'back-red-dawn': ('bs-sky-red-dawn', {}),
    'back-smoke': ('bs-sky-smoke', {'saturation': 0.92}),
    'back-sunrise': ('bs-sky-sunrise', {}),
    'back-court': ('bs-sky-court', {}),
}


def plate(name, look):
    from bs_cut import painting

    image = painting(name).resize((504, 216), Image.Resampling.LANCZOS).convert('RGBA')

    return fold(graded(image, **look), 56).convert('RGB')


if __name__ == '__main__':
    for out, (name, look) in PLATES.items():
        save(plate(name, look), f'{out}.png')
        print(out)
