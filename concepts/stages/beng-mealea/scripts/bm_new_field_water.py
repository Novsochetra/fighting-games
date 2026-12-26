"""The dark water at the temple's foot, from the court on, and as much of the roofs' as one sees from there."""
from bm_new_faces import PAINTED_WATER
from bm_new_road_water import save_water

LENGTHS = [(f'{screen}-a', PAINTED_WATER[screen], start, column)
           for screen, start, column in [('tree', 412, 48), ('library', 716, 96), ('end', 1004, 116)]]
ROOFS = ('ridge-a', 197, 1264, 0)
END = 1400


if __name__ == '__main__':
    save_water('field-water', [*LENGTHS, ROOFS], END)
