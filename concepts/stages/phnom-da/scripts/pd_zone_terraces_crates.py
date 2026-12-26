"""What the raiders have stacked on the masons' wall of the terraces: two of their crates with a bronze bowl on them
and a sack in their red bands, out of `pd-dress-raiders-r2b` at the painting's own pixels. Two more frames at the end of
the mission's breakables; run it again after `pd_zone_cut_wares.py`, which writes the ones before them.

    ~/flux3-env/bin/python pd_zone_terraces_crates.py
"""
from pd_wares_by_hand import into_sheet, whole_and_broken

if __name__ == '__main__':
    into_sheet(whole_and_broken('crates'), 32)
