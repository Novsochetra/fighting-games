"""Phnom Da's birds that its own sheets do not have, cut from the paintings of other missions: what sits and takes
off has its ways of sitting first, then two beats of its wings, all on one canvas."""
import numpy as np

from pd_painted import FLIP, animal, far_birds, nudged, packed

FAR = dict(sat=0.25, light=0.86, air=(168, 182, 186), share=0.45)
STORM = dict(sat=0.45, light=0.95, air=(60, 72, 78), share=0.12)
RAIN = dict(sat=0.8, light=0.95)


def far_egret(frame):
    """One of the far bank's flock, heading left, its four beats."""
    sheet, number, box = (('r4-life-egret', 0, None), ('r4-life-egret', 1, None), ('r4-life-egret', 2, (0, 0, 50, 34)),
                          ('r4-life-egret', 1, None))[frame]

    return packed((13, 10), (animal(sheet, number, box=box, width=13, **FAR), 0, 9))


def far_swallow(frame):
    return packed((9, 6), (animal('np-life-birds', (9, 6)[frame], width=9, sat=0.7, light=1.1, air=(92, 112, 132), share=0.35), 0, 5))


def storm_bird(frame):
    return far_birds(sat=0.3, light=0.75, air=(51, 56, 58), share=0.5)[frame]


def crow(size):
    """It sits, turns its head, draws it in; then up and away to the right."""
    wide, tall = size
    sits = animal('bk-life-crow', 0, height=17, flip=True, **STORM)
    head = (0, 0, sits.width, 5)
    ways = [sits, nudged(sits, head, right=1), nudged(sits, head, down=1)]
    beats = [animal('bk-life-crow', 2, height=17, **STORM), animal('bk-life-crow', 3, width=17, **STORM)]

    return [*(packed(size, (way, (wide - way.width) // 2, tall - 1)) for way in ways),
            *(packed(size, (beat, (wide - beat.width) // 2, foot)) for beat, foot in zip(beats, (tall - 3, tall - 6)))]


def cormorant():
    """On the rope post, its wings held out to dry."""
    dries = animal('np-life-birds', 2, box=(0, 0, 68, 46), width=26, sat=0.6)
    head = (10, 0, 21, 5)

    return [packed((26, 20), (way, 0, 19)) for way in (dries, nudged(dries, head, right=-1), nudged(dries, head, down=1))]


def drying(frame):
    return [*cormorant(), *crow((26, 20))[3:]][frame]


def dove(frame):
    """Down out of the storm, huddled on a ridge."""
    sits = animal('bm-life-dove', 0, height=12, cover=0.45, **RAIN)
    head = (sits.width // 2, 0, sits.width, 4)
    ways = [sits, nudged(sits, head, down=1), nudged(sits, head, right=-1)]
    beats = [animal('bm-life-dove', 3, width=14, **RAIN), animal('bm-life-dove', 1, width=14, **RAIN)]

    return packed((14, 13), ([*ways, *beats][frame], 0, 12 if frame < 3 else 9))


def bee_eater(frame):
    sits = animal('bc-life-birds', 5, height=15, flip=True, **RAIN)
    head = (sits.width // 2, 0, sits.width, 5)
    ways = [sits, nudged(sits, head, down=1), nudged(sits, head, right=-1)]
    beats = [animal('bc-life-birds', 6, box=(0, 0, 41, 26), width=15, flip=True, **RAIN),
             animal('bc-life-birds', 6, box=(0, 14, 41, 42), width=15, flip=True, **RAIN)]

    return packed((15, 15), ([*ways, *beats][frame], 0, 14 if frame < 3 else 10))


def myna():
    """On the masons' stage: it stands, bobs its tail, looks round; then two beats of its wings, to the right."""
    stands = animal('bc-life-myna', 0, height=13, **RAIN)
    ways = [stands, nudged(stands, (0, 8, 4, 13), down=1), nudged(stands, (6, 0, stands.width, 5), down=1)]
    beats = [animal('bc-life-myna', 2, height=14, **RAIN), animal('bc-life-myna', 3, width=15, **RAIN)]

    return [*(packed((21, 14), (way, 4, 13)) for way in ways), *(packed((21, 14), (beat, 3, 13)) for beat in beats)]


def terrace_mynas():
    """The mate on the raiders' heap looks the other way, down the road he comes by, its feet two rows up: a tell is
    drawn three rows down into its cover."""
    pair = myna()
    mate = [packed((21, 16), (frame.transpose(FLIP), 0, 13)) for frame in pair]

    return {f'{name}-{i}': frame for name, frames in (('myna', pair), ('myna-mate', mate)) for i, frame in enumerate(frames)}


def roof_egret(frame):
    """As pale as the house it sits the rain out on."""
    sits = animal('kr-life-wings', 8, height=10, legs=20, sat=0.5, light=0.9, air=(152, 168, 168), share=0.2)
    way = (sits, nudged(sits, (0, 0, sits.width, 4), down=1), sits.transpose(FLIP))[frame]

    return np.asarray(packed((9, 10), (way, 0, 9)))


def door_duck(frame):
    """The duck in the duck house's door: it looks out, looks back in, dabs at the sill."""
    looks = animal('pd-life-ducks', 0, box=(46, 0, 68, 19), height=8, **RAIN)
    way = (looks, looks.transpose(FLIP), nudged(looks, (0, 0, looks.width, 4), down=1))[frame]

    return np.asarray(packed((9, 8), (way, 0, 7)))


def shaded_egret():
    """On its one leg in the great drain, dark against the light."""
    stands = animal('kr-life-wings', 8, height=15, legs=20, flip=True, sat=0.3, light=0.42, air=(92, 84, 76), share=0.35)

    return stands


VILLAGE_BIRDS = {
    **{f'dove-{i}': (lambda frame=i: np.asarray(dove(frame))) for i in range(5)},
    **{f'bee-eater-{i}': (lambda frame=i: np.asarray(bee_eater(frame))) for i in range(5)},
    **{f'roof-egret-{i}': (lambda frame=i: roof_egret(frame)) for i in range(3)},
    **{f'door-duck-{i}': (lambda frame=i: door_duck(frame)) for i in range(3)},
}
