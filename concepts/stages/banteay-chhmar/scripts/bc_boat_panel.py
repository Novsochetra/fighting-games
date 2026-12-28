"""The carved wall by the water gate that the stone boat came out of, and the same wall with the boat home again,
cut from ChatGPT's two paintings of it (chatgpt/boat-home-*.png): both on the same pixels, so the light that
brings the carving back can run up from one to the other.

    ~/flux3-env/bin/python -B bc_boat_panel.py
"""
from bc_art import GAME, MISSION, graded, painting, save

BOATS = GAME / 'sprites/boats'
WIDTH = 214
FRAME = (1, 0, 213, 118)

for name, out in (('empty', 'panel'), ('full', 'home')):
    wall = painting(MISSION / f'chatgpt/boat-home-{name}.png', WIDTH, 40).crop(FRAME)
    save(graded(wall, (0.88, 0.97, 1.0), 0.86), BOATS / f'bc-warboat-{out}.png')
