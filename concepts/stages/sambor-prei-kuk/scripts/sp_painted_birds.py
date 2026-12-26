"""Sambor Prei Kuk's birds, cut from the paintings: `dress/<name>-<frame>.png` and `fx/<name>-<frame>.png`.

    egret-0..2          standing, its head out, stooping; egret-wade-*: the same on a canvas as wide as its wings need
    egret-off-0..4      it leaps, then beats its wings, to the right
    kingfisher-small-0..1 on what the rafts pass
    mo-dove-0..2        settled on the moat's coping, looking left
    te-dove-0..3        on the terrace's roof: at rest, its head drawn in, looking up, pecking
    fo-bee-eater-0..3   at rest, looking up, its tail flicked, its head down; its own twig is the canvas's row 10
    fo-myna-0..3        on the forest's ground: standing, its head up, stooping, pecking
    dove-0..5           at rest, its head turned, wings up, half down, level, its head drawn in; fx/dove-fly-*: the beats
    fx/great-egret-0..3 crossing the sky: wings up, half way, down and half way again
    fx/far-bird-0..2    one of a flock, wings up, half way, down
    fx/kite-0..2        circling, on spread wings and through a stroke
    fx/mo-skein-0..3    white birds far over the moat, each on a beat of its own

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_painted_birds.py
"""
from sp_painted import animal, biggest, by_hand, far_birds, frames, nudged, packed, swung, written

WHITE = dict(sat=0.1, light=1.3, air=(226, 234, 236), share=0.5)
# dark against the sky
HIGH = dict(sat=0.3, light=0.7, air=(42, 48, 56), share=0.5)


def egrets(size):
    """The pond's ripples round its foot stay behind, as it also stands on stone."""
    stands = animal('sp-life-birds', 4, box=(0, 0, 40, 51), by=2, sat=0.9)
    stoops = animal('sp-life-birds', 5, box=(0, 0, 36, 43), by=2, sat=0.9)
    ways = [stands, nudged(stands, (0, 0, stands.width, round(stands.height * 0.3)), right=1), stoops]

    return [packed(size, (way, (size[0] - stands.width) // 2, size[1] - 1)) for way in ways]


def by_beak(size, image, column, row):
    """Laid with the tip of its beak at a spot, so that its head holds its line as the wings beat."""
    tip = max(y for y in range(image.height) if image.getpixel((image.width - 1, y))[3])

    return packed(size, (image, column + 1 - image.width, row - tip + image.height - 1))


def alone(image):
    # the next bird's bill is in its box too
    return biggest(image, join=0)


def egret_off():
    size = 48, 42
    leaps = animal('np-life-egret', 1, by=2)
    beats = [animal('np-life-egret', 2, by=2), animal('bm-life-egret', 1, box=(108, 0, 171, 70), clean=alone, by=2),
             animal('sp-life-birds', 6, by=2), animal('np-life-egret', 3, by=2)]

    return [packed(size, (leaps, 7, 41)), *(by_beak(size, beat, 43, 22) for beat in beats)]


def kingfishers():
    sits = animal('sp-life-birds', 7, by=2)

    return [packed((12, 16), (way, 0, 15)) for way in (sits, nudged(sits, (0, 0, sits.width, 6), down=1))]


def moat_dove():
    settled, = by_hand('moat-dove')
    head = (0, 0, 8, 5)
    ways = [settled, swung(settled, head, down=1), swung(settled, head, right=1)]

    return [packed((17, 12), (way, 0, 11)) for way in ways]


def terrace_dove():
    rests, = by_hand('terrace-dove')
    head = (0, 0, 8, 4)
    ways = [rests, swung(rests, head, down=1), swung(rests, head, right=1), swung(rests, head, down=3)]

    return [packed((17, 13), (way, 0, 12)) for way in ways]


def bee_eater():
    sits = animal('sp-life-birds', 9, by=2, sat=0.85)
    head, tail = (0, 0, sits.width, 6), (0, 16, sits.width, 25)
    ways = [sits, nudged(sits, head, right=1), swung(sits, tail, right=1), nudged(sits, head, down=1)]

    return [packed((16, 25), (way, 0, 24)) for way in ways]


def myna():
    stands = animal('pk-life-birds', 7, by=2)
    head = (9, 0, stands.width, 5)
    ways = [stands, swung(stands, head, right=-1), swung(stands, head, down=1), swung(stands, head, down=2)]

    return [packed((20, 14), (way, 2, 13)) for way in ways]


def great_egret():
    return [by_beak((36, 38), beat, 35, 20) for beat in by_hand('great-egret', 4)]


def doves():
    """Its tail and its feet are on one row, as it stands on the ground too."""
    sits, *beats = by_hand('dove', 4)
    head = (6, 0, sits.width, 4)
    rests, turned, drawn_in = (packed((15, 16), (way, 0, 15)) for way in (sits, swung(sits, head, right=-1), swung(sits, head, down=1)))

    return [rests, turned, *(by_beak((21, 22), beat, 20, 11) for beat in beats), drawn_in]


# where each flies from the picture's corner and which beat it is on; the last has fallen behind
LINE = [(80, 18, 0), (66, 13, 3), (53, 12, 1), (39, 7, 2), (26, 5, 0), (6, 0, 3)]


def skein(beat):
    """White over the blue, and next to nothing over a white cloud: a flock of dark marks crossed one there and drew
    two eyes and a mouth on it."""
    up, half, down = (animal('bs-life-birds', number, box=box, by=2, **WHITE) for number, box in ((1, None), (3, None), (4, (24, 0, 48, 23))))
    placed = [((up, half, down, half)[(beat + start) % 4], left, top + 9) for left, top, start in LINE]

    return packed((94, 30), *placed)


DRESS = {
    'egret': lambda: egrets((20, 26)), 'egret-wade': lambda: egrets((48, 42)), 'egret-off': egret_off,
    'kingfisher-small': kingfishers, 'mo-dove': moat_dove, 'te-dove': terrace_dove,
    'fo-bee-eater': bee_eater, 'fo-myna': myna,
}


def kites():
    """Over the Ravine, seen from below: on spread wings, then a stroke with them drawn in and out again."""
    return [packed((12, 18), (animal('pk-life-birds', number, by=1.6, **HIGH), 0, foot)) for number, foot in ((4, 17), (6, 12), (5, 15))]


def build():
    dressed = {name: picture for bird, cut in DRESS.items() for name, picture in frames(f'dress/{bird}', cut()).items()}

    dove = doves()

    return {**dressed, **frames('dress/dove', dove), **frames('fx/dove-fly', dove[2:5]), **frames('fx/great-egret', great_egret()), **frames('fx/mo-skein', map(skein, range(4))),
            **frames('fx/far-bird', far_birds(**HIGH)), **frames('fx/kite', kites())}


if __name__ == '__main__':
    written(build())
