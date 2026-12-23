"""Shrunken poses kept from run to run: cutting one takes a second, and a sheet is looked at often."""
import hashlib
import pickle

from bm_raider_inks import INKS
from bm_raider_poses import RAIDERS, leaning, shrunken
from bm_source import CACHE


def kept(name, make, *what):
    """What `make` gives, from the cache if nothing it hangs on has changed."""
    inks = INKS[name]
    known = (what, RAIDERS[name], inks.sources.tolist(), inks.owner.tolist(), inks.loud.tolist(), inks.dark.tolist())
    path = CACHE / f'raider-{name}-{hashlib.md5(repr(known).encode()).hexdigest()}.pkl'
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(pickle.dumps(make()))

    return pickle.loads(path.read_bytes())


def poses_of(name):
    return kept(name, lambda: shrunken(name), 'all')


def turned_pose(name, pose, degrees, middle, rub=(), only=()):
    """A pose turned `degrees` to the left round a point of its picture: without what lies in `rub`, or
    nothing but what lies in `only`."""
    make = lambda: leaning(name, pose, degrees, middle, rub, only)  # noqa: E731

    return kept(name, make, pose, degrees, middle, rub, only)
