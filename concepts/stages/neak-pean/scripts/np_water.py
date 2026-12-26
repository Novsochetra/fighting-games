"""All of Neak Pean's clear water, every picture its engine lays (src/render/scene/flood/flood-art.js and
clear-water/clear-art.js) and what it throws up, into `assets/`. Dark, still and seen into: its surface, its
body and its line are cut from paintings, and one file holds each zone's tones (np_water_looks.py).

    np_water_front.py       <look>-flood, -flood-back, -clear-depth, -clear-shore (the causeway's without <look>)
    np_water_line.py        <look>-clear-line, -clear-meets
    np_water_light.py       the ripples' light and the glints, added
    np_water_marks.py       the wet foot of a wall, waders, splashes, waves
    np_water_rings.py       rings, and a flame's light on the water
    np_water_fish.py        the shoals
    np_water_sunk.py        bubbles; the floor and what lies on it is np_small_bed.py's
    np_water_causeway.py, np_water_weirs.py, np_water_small.py, np_water_wash.py    falls and splashes

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_water.py
"""
import np_water_causeway
import np_water_fish
import np_water_front
import np_water_light
import np_water_marks
import np_water_rings
import np_water_small
import np_water_sunk
import np_water_wash
import np_water_weirs
from np_gallop_lake import back
from np_water_tools import FRAMES, keep_all


def build():
    # the gallop's far water runs by in lanes, so only slicks lie over it
    out = {f'gallop-flood-back-{frame}': back(frame) for frame in range(FRAMES)}
    for part in (np_water_front, np_water_light, np_water_marks, np_water_fish):
        out |= part.build()

    return out


if __name__ == '__main__':
    print(len(keep_all(build())), 'sheets')
    for part in (np_water_rings, np_water_causeway, np_water_weirs, np_water_small, np_water_wash, np_water_sunk):
        part.keep()
