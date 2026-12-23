"""The frog that lives in the drowned gallery, on the lip of a fallen pillar's foot: from the side, its head up, its hind leg folded,
and the moon along its back alone. Its throat goes in and out, and now and then it shuts its eye."""
from bm_inks import MARIGOLD, OUTLINE, in_light
from bm_kit_matter import ramp
from bm_scene_sanctuary_life import from_rows

SKIN = ramp('#173f44', '#2f6a5c', '#5c9470', '#b4d29a')
# o its line, d m its shade and its skin, l the moon on it, t its throat, g k its eye
INKS = dict(o=OUTLINE['heap'], d=SKIN[0], m=SKIN[1], t=SKIN[2], l=SKIN[3], g=in_light(MARIGOLD, 'heap')[4], k=OUTLINE['heap'])
HEAD = {
    'open': ('...oo........', '..ogko.......', '.ommmmoo.....'),
    'shut': ('.............', '...ooo.......', '.ommmmoo.....'),
}
BODY = ('ommmmmlloo...', 'odddmmmmlloo.')
THROATS = {
    'in': ('.oottmmmmmlo.', '..ottmmoomllo'),
    'half': ('.otttmmmmmlo.', '.ootttmoomllo'),
    'out': ('ottttmmmmmlo.', 'ottttmmoomllo'),
}
LEGS = ('..oottmodmmmo', '...ommoddmmdo', '..oomdommddoo', '.ommoommmmmmo', '.oooooooooooo')
FRAMES = (('open', 'in'), ('shut', 'in'), ('open', 'out'), ('open', 'half'))


def frog(frame):
    head, throat = FRAMES[frame]

    return from_rows((*HEAD[head], *BODY, *THROATS[throat], *LEGS), INKS)


FROG = {f'dress/heap-frog-{i}': (lambda i=i: frog(i)) for i in range(len(FRAMES))}
