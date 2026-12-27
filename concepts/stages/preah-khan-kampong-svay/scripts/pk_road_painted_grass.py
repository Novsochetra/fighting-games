"""The dry grass before the left half of the white tree's foot (`road/painted-grass-*`), so that its trunk does not end in one level
line: the fuller tuft of `wall-things-2`, in the wind like the one on its right.

    ~/flux3-env/bin/python pk_road_painted_grass.py
"""
from pk_wall_painted_pieces import plant
from pk_wall_painted_save import save
from pk_wall_right_life import BENDS, bent

if __name__ == '__main__':
    for number, bend in enumerate(BENDS):
        save(f'painted-grass-{number}', bent(plant('grass'), bend), 24, 'road')
