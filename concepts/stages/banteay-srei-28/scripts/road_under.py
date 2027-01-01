"""The ragged ceiling under the road, cut free from its painting for Pixelize's tile set 7 (`underside`).

    chatgpt/ground/road-under-strip.png

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python road_under.py
"""
from PIL import Image

from sd_art import MISSION, cleared, graded

GROUND = MISSION / 'chatgpt/ground'
# the first strip with all that hangs from it, its thick upper part left out: the ground's own rim lies over it
STRIP = (0, 222, 1536, 460)
# no light falls on a ceiling
TONE = {'multiply': (0.62, 0.6, 0.62), 'saturation': 0.8}
MARGIN = 40
MAGENTA = (255, 0, 255)

if __name__ == '__main__':
    painted = Image.open(GROUND / 'road-under.png').convert('RGB').crop(STRIP)
    strip = Image.new('RGBA', painted.size, MAGENTA)
    strip.alpha_composite(graded(cleared(painted), **TONE))
    free = Image.new('RGB', (strip.width + MARGIN * 2, strip.height + MARGIN * 2), MAGENTA)
    free.paste(strip.convert('RGB'), (MARGIN, MARGIN))
    free.save(GROUND / 'road-under-strip.png')
