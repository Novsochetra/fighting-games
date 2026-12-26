"""The strips of the Prow Bearer's sheet, frame by frame, as src/data/enemies/types/prow-raiders.js
names them: which painted pose, and what lies or flies beside him.
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class Part:
    # a pose or a thing, how far ahead of his feet and how high its lowest pixel is, in the sheet's
    # pixels, and whether it is seen mirrored or upside down
    name: str
    ahead: int = 0
    over: int = 0
    mirrored: bool = False
    upended: bool = False


def frames(names):
    return [(Part(name),) for name in names.split()]


def stepped(names, shifts):
    """The planted foot stays in place: what the painter was off by is shared with his body."""
    return [(Part(name, ahead),) for name, ahead in zip(names.split(), shifts, strict=True)]


def turning(middle, views):
    """A thing in the air, its middle always the same height over the frame's foot."""
    return [(Part(name, over=('middle', middle), mirrored='m' in how, upended='u' in how),) for name, how in views]


# the board where he let it fall, as the game leaves it there (sim/fx/kept-gear.js)
ON_GROUND = (Part('lies', 24),)

# he shakes behind his board before he lets go
DUCKS = [*frames('braced crouch'), (Part('crouch', -1),)]

HIS = {
    'idle': frames('idle1 idle2 idle3 idle2'),
    # half of what the painter's planted foot is off by, so that it goes back with the road and he does
    # not jerk
    'walk': stepped('walk1 walk2 walk3 walk4 walk5 walk6 walk7 walk8', (0, 1, -2, 0, 0, 1, -2, 0)),
    'attack': frames('aside windup highest upright over blow low after back'),
    # a blow pushes him back behind the board, which stands upright in all of these: so worn it is worn
    # in each
    'hurt': [(Part('skid', -4),), (Part('skid', -2),), *frames('rise braced')],
    # with a worn board, which was never painted leaning, he leaps and charges as he holds it upright
    'worn-hop': frames('leap leap land'),
    'worn-rush': [*DUCKS, *frames('lean run1 run2 run3 run2 skid planted')],
    'getup': [*((*ON_GROUND, Part(name)) for name in ('sit1', 'sit2', 'sit3')), *frames('kneel heave rise planted')],
    'block': [(Part('braced', -4),), (Part('braced', -2),), *frames('idle1')],
    # end over end it looks much the same: half a turn on, the same views serve again, but for its back
    'loose': [*turning(34, (('whole', ''), ('slants', ''), ('lies', ''), ('slants', 'u'), ('bareback', 'u'),
                            ('slants', ''), ('lies', ''), ('slants', 'u'))), *frames('leans lies')],
}

# what is drawn the same however worn the board is
PLAIN = {
    'turn': frames('front'),
    'reel': frames('burst empty'),
    'dead': frames('thrown thrown thrown flying flying shoulders lying'),
    'hop': frames('pushes flies lands'),
    'rush': [*DUCKS, *frames('digs strides drives bounds passes skid planted')],
    'oar': [*turning(22, (('oar', ''), ('oarSlants', ''), ('oarLies', ''), ('oarSlants', 'u'), ('oar', 'u'),
                          ('oarSlants', 'mu'), ('oarLies', 'm'), ('oarSlants', 'm'))), *frames('oarLies')],
    'halfHigh': [*turning(16, (('upper1', ''), ('upper2', ''), ('upper3', ''), ('upper3', 'm'), ('upper4', 'm'),
                               ('upper1', 'm'))), *frames('upper2')],
    'halfLow': [*turning(18, (('lower1', ''), ('lower3', ''), ('lower3', 'm'), ('lower1', 'm'), ('lower4', 'm'),
                              ('lower1', 'mu'), ('lower1', 'u'), ('lower4', ''))), *frames('lower4')],
    'bare-idle': frames('breath1 breath2 breath3 breath2'),
    'bare-walk': stepped('stride1 stride2 pass1 pass2 knee2', (0, -1, 0, 1, 2)),
    'bare-attack': frames('breath1 bareAside bareHigh bareHigh bareOver strike bareLow bareLow breath1'),
    'bare-hurt': frames('bareStruck bareStruck bareStruck breath1'),
    'bare-hop': frames('bareLeap bareLand knee'),
    'bare-getup': frames('sit1 sit2 sit3 knee breath1'),
}

# the stages of the board's wear, each with a row for every strip of HIS
STAGES = ('cracked', 'split')
