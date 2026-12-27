"""What gives way under him at the Outer Wall's right end, saved to the game: the hall's roof, whole, then sagging one by one
along its joints, then the two slabs at the walls that go on standing (`fall-roof-0` to `-3`, `fall-ends`), and the broken floor
he falls on through. The hall under that is saved by `pk_hall_painted_fall.py`, what comes down with him by
`pk_hall_painted_fallen.py`."""
from pk_wall_painted_save import save
from pk_wall_right_lip import lip
from pk_wall_right_roof import ends, roof

# how many rows each slab has sunk in each picture, the last as they break off: the middle one is under him
SAGS = ((0, 0, 0, 0, 0), (0, 0, 1, 0, 0), (0, 1, 2, 1, 0), (0, 2, 4, 2, 0))


def saves():
    for i, sags in enumerate(SAGS):
        save(f'fall-roof-{i}', roof(sags), 48)
    save('fall-ends', ends(), 48)
    save('fall-lip', lip(), 64)
