"""Which painted picture of the Ap each frame of her sheet shows, strip by strip (`AP_STRIPS`,
src/data/enemies/heap-sheets.js). A picture that several frames show costs the packed sheet nothing."""
from bm_new_ap_shots import Shot

IDLE = [Shot('idle', i) for i in range(1, 7)]
AWAKE = Shot('idle', 4, looks=('idle', 3))
DRIFT = [Shot('drift', i) for i in range(1, 7)]
RISE = [Shot('rise', i) for i in range(1, 7)]
CLOSING, COVERED, WRAPPED, HIT, REELS, FRONT = (Shot('dark', i) for i in range(1, 7))
STRANDS = Shot('dark', 3, lines=True)
WHIPPED, BOUND, PULLS, STRAINS, SNAPPED, DAZED = (Shot('thorns', i) for i in range(1, 7))
# her hair on its way down, and her eyes still wide
TREMBLES = Shot('rise', 5, looks=('rise', 4))


def dazed(*at):
    return Shot('thorns', 6, at=at)


STRIPS = {
    # she shuts her eyes on every second round of the wave
    'idle': [*IDLE[:3], AWAKE, *IDLE[4:], *IDLE],
    'walk': DRIFT,
    'attack': [IDLE[0]],
    'hurt': [HIT, Shot('dark', 4, at=(-4, -2)), REELS, RISE[0]],
    'ko': [IDLE[0]] * 9,
    'apSwoop': [
        Shot('swoop', 1, at=(-2, 0)),
        Shot('swoop', 1, at=(-4, 0)),
        Shot('level', 2, at=(-6, -2)),
        *[Shot('level', i) for i in (1, 2, 3)],
        Shot('swoop', 6, at=(2, 0)),
        Shot('swoop', 1),
        DRIFT[1],
        Shot('swoop', 2, at=(-6, -2)),
    ],
    'hairLash': [
        RISE[0],
        RISE[1],
        Shot('lash', 1, at=(-4, 0)),
        Shot('lash', 2, at=(-6, 0)),
        Shot('lash', 3, at=(-2, 0)),
        Shot('lash', 3, at=(0, 2)),
        Shot('lash', 3, at=(4, 2)),
        Shot('lash', 4, at=(4, 2)),
        *[Shot('strike', i, at=(4, 2)) for i in (1, 2)],
        Shot('strike', 3, at=(2, 0)),
        Shot('strike', 4),
        IDLE[5],
    ],
    'apWisps': [RISE[0], RISE[1], RISE[4], RISE[2], RISE[3], RISE[4], RISE[5], IDLE[5]],
    'lightsOut': [IDLE[3], CLOSING, COVERED, WRAPPED, RISE[2], RISE[4], RISE[0], IDLE[5], STRANDS],
    'stoneFall': [RISE[0], RISE[1], RISE[2], RISE[3], TREMBLES, RISE[4], RISE[5]],
    # she kindles with her eyes shut still, as the move that follows puts her light out again
    'falseLights': [IDLE[0], CLOSING, COVERED, WRAPPED, STRANDS, COVERED, CLOSING, IDLE[3]],
    'apCaught': [WHIPPED, BOUND, BOUND, PULLS, BOUND, STRAINS, SNAPPED, DAZED],
    # her head sways, slow and heavy
    'apFound': [REELS, DAZED, dazed(2, 0), dazed(0, 2), dazed(-2, 0), DAZED, IDLE[5]],
    'yield': [
        IDLE[3],
        *[Shot('home', 1)] * 2,
        *[Shot('home', 2)] * 2,
        *[Shot('small', i) for i in (1, 2)],
        Shot('home', 3),
        *[Shot('small', i) for i in (3, 4, 5, 6)],
    ],
    'setOff': [Shot('level', 4), DRIFT[0]],
    # from one side to the other: her flower is still where it was, and then where it will be
    'turn': [Shot('dark', 6, mirrored=True), FRONT],
    'plunge': [Shot('swoop', i) for i in (3, 4, 5)],
    # the ends of a lash that a stone has stopped, hung by the edge of it: they begin before it, in her hair
    'wound': [Shot('level', i, at=(-14, -16), tips=True) for i in (5, 6)],
}
