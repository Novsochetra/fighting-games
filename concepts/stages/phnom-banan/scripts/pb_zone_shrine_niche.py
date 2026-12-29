"""The drip shrine as the Shrine Cave shows it: whole, on the road's own plane, raised on a low kerb,
its crown grown together with the pillar that comes down from the roof."""
import numpy as np
from PIL import Image

from pb_art import BACKDROPS, save
from pb_fit import folded
from pb_layers_cave_kit import placed, read
from pb_layers_cave_niche import BEATS, FLAME_BOX, burning, put_out, unhung
from pb_layers_day_kit import LIGHT, mix, rgb
from pb_zone_shrine_ledges import LONG, OVER, SHORT, column, slab

WIDE = 252
SHRINE = (4, 32)
# the dais it stands on is at this row, and its kerb goes a little under the crust of it
FOOT, KERB = 178, 163
# past the dais's two ends the walk line is lower, and the kerb goes down to it
DAIS, LOW = (36, 208), 188
SHADE, CANDLES = '#466f69', '#d9a45e'
# the candles' light comes over the brim under each of their three groups
GLOWS = [(58, 40), (122, 52), (186, 40)]


def shrine():
    return Image.fromarray(unhung(put_out(np.asarray(read('drip-shrine', 244, keyed=True)).copy())), 'RGBA')


def kerb():
    """A low brim all along its foot: a lip of flowstone in short points over its own shade."""
    spans = [SHORT, LONG, ((280, 318), 134), LONG, ((270, 318), 134)]
    lip = np.asarray(slab(spans, [OVER + 5] * sum(end - start for (start, end), _ in spans), 41)).copy()
    tall = LOW - KERB
    out = np.zeros((tall, lip.shape[1], 4), np.uint8)
    rock = np.asarray(Image.open(BACKDROPS / 'pb-shrine-back.png').convert('RGB')).astype(float) @ LIGHT
    for i in range(lip.shape[1]):
        near = max(0, *(1 - abs(i - middle) / reach for middle, reach in GLOWS))
        for row in range(OVER, FOOT - KERB if DAIS[0] <= i < DAIS[1] else tall):
            grain = round((rock[(row + 30) % rock.shape[0], (i + 60) % rock.shape[1]] - 122) / 18) * 0.07
            tone = mix(rgb(SHADE), rgb('#2a5054'), np.clip(0.25 - grain, 0, 1))
            tone = mix(tone, rgb(CANDLES), round(near * 5) / 5 * 0.62)
            out[row, i] = (*tone.round().astype(np.uint8), 255)

    whole = placed(out.shape[1], [(Image.fromarray(out, 'RGBA'), 0, 0), (Image.fromarray(lip[:tall], 'RGBA'), 0, 0)], tall)

    return whole.crop((0, 0, WIDE - 8, tall))


def pillar():
    # over its crown, the broad end up
    return column((8, 8, 72, 62))


def standing():
    left, top = SHRINE
    items = [(pillar(), 92, -6), (shrine(), left, top), (kerb(), 4, KERB)]

    return folded(placed(WIDE, items), 64)


if __name__ == '__main__':
    print('flow', SHRINE[0] + FLAME_BOX[0], SHRINE[1] + FLAME_BOX[1], BEATS)
    save(standing(), 'shrine-drip.png')
    save(burning(), 'shrine-drip-flow.png')
