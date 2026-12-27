"""Cuts the whole Lily Moat out of ChatGPT's paintings, `moat-scene`, `moat-parts`, `moat-landing-own` and `moat-landing-parts-own`, with
the herons of `baray-things` and the egrets and broken pots of `dust-and-egrets-own`, and saves its pictures to the game.

    ~/flux3-env/bin/python pk_moat_painted.py
    MOAT_OUT=<folder> ~/flux3-env/bin/python pk_moat_painted.py    a trial: into that folder, laid out as the game's `assets`
"""
import runpy

# the far quay has the near water at its edge, so it comes after that
PARTS = ('sky', 'far', 'water', 'serpent', 'raft', 'lotus', 'flooded', 'drain', 'near_quay', 'posts', 'far_quay', 'omen', 'splash',
         'shards')

if __name__ == '__main__':
    for part in PARTS:
        runpy.run_module(f'pk_moat_painted_{part}', run_name='__main__')
