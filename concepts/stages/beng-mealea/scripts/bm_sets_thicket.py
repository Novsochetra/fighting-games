"""The heap of loose thorny canes that lies about the raiders' camps, after thorns.png. The court's two thickets are
bm_scene_sanctuary_thorns.py."""
from bm_props_matter import tight
from bm_sets_cut import cut, lined, matter


def heap():
    """Loose thorny canes thrown down where a fence was being bound: the painting's own, as they are."""
    out = matter(cut('thorns', (320, 192, 378, 224)), 'bamboo lotus clay')

    return lined(tight(out))
