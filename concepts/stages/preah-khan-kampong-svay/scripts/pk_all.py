"""Makes every picture of the mission anew, each script after those whose pictures it reads, in about ten minutes.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python pk_all.py              # all of it
    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python pk_all.py pk_krut      # from this script on
"""
import subprocess
import sys
from pathlib import Path

KITS = ('pk_kit_road', 'pk_bed_kit', 'pk_laterite_kit', 'pk_gallery_kit', 'pk_court_kit', 'pk_wall_painted_kit')
SHARED = ('pk_fx_light', 'pk_fx_fire', 'pk_fx_pot', 'pk_fx_rocks', 'pk_fx_splash', 'pk_fx_steps', 'pk_dust_own', 'pk_dust_painted',
          'pk_shared_flames', 'pk_shared_signs', 'pk_shared_bridge', 'pk_goods_pieces')
# one sheet of jars and goods: each adds its cells to those of the one before, and the moat's shards come last
WARES = ('pk_breakables', 'pk_wall_painted_goods', 'pk_breakables_low_wares')
KRUT = ('pk_krut', 'pk_krut_painted_wind', 'pk_krut_marks', 'pk_krut_perch', 'pk_krut_pack')
# the galleries begin with the pictures of their road, and the moat reads the galleries' evening
ZONES = ('pk_road_painted', 'pk_road_grown', 'pk_road_life', 'pk_baray_painted', 'pk_wall_painted', 'pk_wall_painted_front',
         'pk_wall_birds', 'pk_hall_painted_road', 'pk_hall_painted', 'pk_moat_painted', 'pk_court_painted')
PIXELLAB = tuple(f'pk_pixellab_{part}' for part in ('birds', 'chest', 'devil', 'dust', 'earth', 'feather', 'feet', 'light', 'plumes',
                                                    'roof_dust', 'spray', 'stone', 'stone_dust'))
# the bull, the cart, and the sheets that show what the others made
LAST = ('pk_boats', 'pk_krut_fx', 'pk_hall_painted check')
ORDER = KITS + SHARED + WARES + KRUT + ZONES + PIXELLAB + LAST


def main(first=ORDER[0]):
    for name in ORDER[ORDER.index(first):]:
        print(f'== {name}', flush=True)
        script, *rest = name.split()
        subprocess.run([sys.executable, Path(__file__).with_name(f'{script}.py'), *rest], check=True)


if __name__ == '__main__':
    main(*sys.argv[1:])
