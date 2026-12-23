"""The light in the niche: one round over both its candles, gold at the lotus and the gallery's slate again before it is
at the lintel, made as every lamp's is (bm_scene_pass_lamps.py) and laid on with the canvas's `hard-light`; run after
bm_scene_pass_unlit.mjs.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bm_scene_pass_shrine.py
"""
from bm_art import save
from bm_scene_pass_lamps import Zone, lamp_round

# its middle in the zone, as the game lays it (beng-mealea-passages-light.js)
MIDDLE = (756, 116)

if __name__ == '__main__':
    zone = Zone()
    place = len(zone.reach.flames) - 1
    for turn in range(3):
        picture = lamp_round(MIDDLE, zone.steps(place, turn / 2), zone, glows=True)
        print(save(picture, f'backdrops/beng-mealea/fx/pass-shrine-{turn}.png', soft=True))
