"""The dark water the galleries stand in, from what one still sees of the Rubble Field's to the roofs' end."""
from bm_new_faces import PAINTED_WATER
from bm_new_road_water import save_water
from bm_new_roofs import SCREENS

# (screen, from this pixel of the zone on, the painted column there)
LENGTHS = [('ridge', -188, 0), ('fig', 192, 16), ('hearth', 512, 0), ('porch', 896, 128),
           ('porch', 1144, 210)]
FIELD = ('end-a', PAINTED_WATER['end'], -470, 94)
END = 1240


if __name__ == '__main__':
    roofs = [(SCREENS[name][0], SCREENS[name][2] + 2, start, at) for name, start, at in LENGTHS]
    save_water('roofs-water', [FIELD, *roofs], END)
