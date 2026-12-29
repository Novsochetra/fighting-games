"""The stalactites that come down in the Shrine Cave, what is left of them, and the floor's cracks."""
from pb_dress_cave_tools import cut, still


def falls_pieces():
    drop = lambda index: cut('stalactite-fall', index, 128)
    crust = lambda index: cut('floor-break', index, 276)

    return {
        'sh-drop': still(drop(7)),
        'sh-drop-mid': still(drop(4)),
        'sh-drop-small': still(drop(1)),
        'sh-shards': still(drop(3), sink=1),
        'sh-shard-chip': still(drop(2), sink=1),
        'sh-shard-bits': still(drop(6), sink=1),
        'sh-drop-shadow': still(drop(8), sink=1),
        'sh-crust': still(crust(0), sink=4),
        'sh-crust-sag': still(crust(1), sink=6),
        'sh-crust-end': still(crust(2), sink=4),
    }
