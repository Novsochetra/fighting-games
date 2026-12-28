"""Paints every picture of the moat's boats into assets/sprites/boats/ (the carved wall is bc_boat_panel.py's):
  python bc_boats.py
"""
from bc_boat_gear import paint_gear
from bc_boat_raiders import paint_raider_boats
from bc_boat_soldier import paint_soldier_boat
from bc_boat_war import paint_war_boat


def main():
    for paint in (paint_war_boat, paint_gear, paint_soldier_boat, paint_raider_boats):
        for picture in paint():
            print(picture.size, len(picture.getcolors(4096)), flush=True)


if __name__ == '__main__':
    main()
