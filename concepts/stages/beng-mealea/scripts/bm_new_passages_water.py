"""The black water the Passages stand in, off the four finished screens, with the lamps that lie on it."""
from bm_new_passages import LEFT, RIGHT, SCREENS
from bm_new_road_water import save_water

# (screen, from this pixel of the zone on, the painted column there)
LENGTHS = [('heap', LEFT, 110), ('heap', 0, 0), ('hall', 366, 14), ('niche', 706, 30), ('shaft', 984, 116),
           ('shaft', 1252, 250)]


if __name__ == '__main__':
    save_water('pass-water', [(SCREENS[name][0], SCREENS[name][3] + 2, start, at) for name, start, at in LENGTHS], RIGHT)
