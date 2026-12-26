"""Sambor Prei Kuk's birds, cut from the paintings: `dress/<name>-<frame>.png` and `fx/<name>-<frame>.png`.

    egret-0..2          standing, its head out, stooping; egret-wade-*: the same on a canvas as wide as its wings need
    egret-off-0..4      it leaps, then beats its wings, to the right
    egret-small-0..2    a size down, on what the rafts pass, and kingfisher-small-0..1 with it
    mo-dove-0..2        settled on the moat's coping, looking left
    te-dove-0..3        on the terrace's roof: at rest, its head drawn in, looking up, pecking
    fo-bee-eater-0..3   at rest, looking up, its tail flicked, its head down; its own twig is the canvas's row 10
    fo-myna-0..3        on the forest's ground: standing, its head up, stooping, pecking
    fx/hornbill-0..2    crossing the sky, wings up, level, down
    fx/far-bird-0..2    one of a flock, wings up, half way, down
    fx/kite-0..2        circling, on spread wings and through a stroke
    fx/mo-skein-0..3    egrets far over the moat, each on a beat of its own

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_painted_birds.py
"""
from sp_painted import animal, biggest, far_birds, frames, nudged, packed, swung, trimmed, written

WADER = dict(legs=36, sat=0.9)
FAR_BLUE = dict(sat=0.95, light=1.05, air=(62, 92, 112), share=0.14)
HAZY = dict(sat=0.4, light=1.05)
# dark against the sky
HIGH = dict(sat=0.3, light=0.7, air=(42, 48, 56), share=0.5)


def egrets(size, tall):
    """The pond's ripples round its foot stay behind, as it also stands on stone."""
    stands = animal('sp-life-birds', 4, box=(0, 0, 40, 51), height=tall, **WADER)
    stoops = animal('sp-life-birds', 5, box=(0, 0, 36, 43), height=round(tall * 43 / 51), **WADER)
    ways = [stands, nudged(stands, (0, 0, stands.width, round(tall * 0.3)), right=1), stoops]

    return [packed(size, (way, (size[0] - stands.width) // 2, size[1] - 1)) for way in ways]


def by_beak(size, image, column, row):
    """Laid with the tip of its beak at a spot, so that its head holds its line as the wings beat."""
    tip = max(y for y in range(image.height) if image.getpixel((image.width - 1, y))[3])

    return packed(size, (image, column + 1 - image.width, row - tip + image.height - 1))


def egret_off():
    size = 42, 38
    leaps = animal('np-life-egret', 1, width=31, legs=36)
    beats = [animal('np-life-egret', 2, width=27, legs=52), animal('bm-life-egret', 1, box=(108, 0, 171, 70), width=28, legs=52),
             animal('sp-life-birds', 6, width=27), animal('np-life-egret', 3, width=27)]

    return [packed(size, (leaps, 7, 37)), *(by_beak(size, beat, 38, 20) for beat in beats)]


def kingfishers():
    sits = animal('sp-life-birds', 7, height=12)

    return [packed((10, 12), (way, 0, 11)) for way in (sits, nudged(sits, (0, 0, sits.width, 5), down=1))]


def moat_dove():
    settled = animal('pk-life-birds', 9, height=11, flip=True, sat=0.9)
    head = (0, 0, settled.width // 2, 5)
    ways = [settled, nudged(settled, head, down=1), nudged(settled, head, right=1)]

    return [packed((17, 11), (way, 0, 10)) for way in ways]


def terrace_dove():
    rests = animal('bc-life-birds', 7, width=15, sat=0.9, light=0.95)
    head = (0, 0, 6, 5)
    ways = [rests, nudged(rests, head, down=1), nudged(rests, head, right=1), nudged(rests, (0, 0, 6, 6), right=-1, down=3)]

    return [packed((15, 12), (way, 0, 11)) for way in ways]


def bee_eater():
    sits = animal('sp-life-birds', 9, height=22, legs=30, sat=0.85)
    head, tail = (0, 0, sits.width, 5), (0, 14, sits.width, 22)
    ways = [sits, nudged(sits, head, right=1), swung(sits, tail, right=1), nudged(sits, head, down=1)]

    return [packed((14, 22), (way, 0, 21)) for way in ways]


def myna():
    stands = animal('pb-life-myna', 0, height=17, legs=44)
    stoops = animal('pb-life-myna', 1, width=20, legs=30)
    ways = [stands, nudged(stands, (6, 0, stands.width, 5), right=1), stoops, nudged(stoops, (11, 0, 20, 6), down=2)]

    return [packed((20, 17), (way, 0 if way.width > 17 else 2, 16)) for way in ways]


def without(box):
    """Its neighbour's bill or tail, which the painting has in the same corner, taken off."""
    def cleaned(image):
        out = image.copy()
        out.paste((0, 0, 0, 0), box)

        return trimmed(biggest(out))

    return cleaned


def hornbill():
    beats = [animal('kk-life-birds', 0, width=34, **FAR_BLUE),
             animal('kk-life-birds', 2, box=(0, 0, 46, 26), clean=without((38, 15, 46, 26)), width=33, **FAR_BLUE),
             animal('kk-life-birds', 2, box=(40, 0, 85, 26), clean=without((0, 0, 7, 16)), width=33, **FAR_BLUE)]

    return [by_beak((36, 30), beat, 35, 18) for beat in beats]


# where each flies from the picture's corner and which beat it is on; the last has fallen behind
LINE = [(80, 18, 0), (66, 13, 3), (53, 12, 1), (39, 7, 2), (26, 5, 0), (6, 0, 3)]


def skein(beat):
    """White over the blue, and next to nothing over a white cloud: a flock of dark marks crossed one there and drew
    two eyes and a mouth on it."""
    up, half, down = (animal('r4-life-egret', number, box=box, width=11, flip=True, **HAZY)
                      for number, box in ((0, None), (1, None), (2, (0, 0, 50, 34))))
    placed = [((up, half, down, half)[(beat + start) % 4], left, top + 7 + ((beat + start) % 4 != 2)) for left, top, start in LINE]

    return packed((92, 28), *placed)


DRESS = {
    'egret': lambda: egrets((20, 26), 26), 'egret-wade': lambda: egrets((42, 38), 26), 'egret-off': egret_off,
    'egret-small': lambda: egrets((16, 21), 21), 'kingfisher-small': kingfishers, 'mo-dove': moat_dove, 'te-dove': terrace_dove,
    'fo-bee-eater': bee_eater, 'fo-myna': myna,
}


def kites():
    """Over the Ravine, seen from below: on spread wings, then a stroke with them drawn in and out again."""
    return [packed((11, 17), (animal('pk-life-birds', number, width=11, cover=0.4, **HIGH), 0, foot)) for number, foot in ((4, 16), (6, 12), (5, 14))]


def build():
    dressed = {name: picture for bird, cut in DRESS.items() for name, picture in frames(f'dress/{bird}', cut()).items()}

    return {**dressed, **frames('fx/hornbill', hornbill()), **frames('fx/mo-skein', map(skein, range(4))),
            **frames('fx/far-bird', far_birds(**HIGH)), **frames('fx/kite', kites())}


if __name__ == '__main__':
    written(build())
