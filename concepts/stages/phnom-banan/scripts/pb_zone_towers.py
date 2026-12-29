"""Every picture of the last screen, The Five Towers, and of the hoist's way out into it.

    ~/flux3-env/bin/python pb_zone_towers.py
"""
import pb_zone_towers_fire
import pb_zone_towers_lamps
import pb_zone_towers_stones
import pb_zone_towers_well
from pb_art import save
from pb_fit import folded
from pb_zone_towers_five import five
from pb_zone_towers_sky import clouds, plain, sky

if __name__ == '__main__':
    save(folded(sky(), 32), 'evening-sky.png')
    save(folded(clouds(), 24), 'evening-clouds.png')
    save(folded(plain(), 20), 'evening-plain.png')
    save(folded(five(), 32), 'evening-five.png')
    pb_zone_towers_fire.build()
    pb_zone_towers_lamps.build()
    pb_zone_towers_stones.build()
    pb_zone_towers_well.build()
