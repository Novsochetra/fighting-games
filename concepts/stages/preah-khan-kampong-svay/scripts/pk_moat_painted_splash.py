"""What a body throws up that falls in the Lily Moat (`sprites/fx/pkMoatSplash`): the game's own splash, frame by frame, in the
tones of this water and of the last light on it. It is made to come up from under the screen, so its last rows end level; here one sees
where it leaves the water, and they are broken into short strokes by hand (`chatgpt/rework/mended/moat-splash.png`).

    ~/flux3-env/bin/python pk_moat_painted_splash.py
"""
import numpy as np
from PIL import Image

from pk_moat_painted_keep import ASSETS, kept
from pk_moat_painted_tones import graded
from pk_wall_painted_cut import mended

FX = ASSETS / 'sprites' / 'fx'
SPRAY = ((40, (38, 46, 43)), (85, (55, 64, 57)), (130, (82, 84, 70)), (175, (122, 110, 84)), (215, (170, 142, 102)), (245, (206, 176, 128)))

if __name__ == '__main__':
    own = np.array(Image.open(FX / 'spMoatSplash.png').convert('RGBA')).astype(float)
    own[mended('moat-splash')[..., 3] == 0] = 0
    kept('pkMoatSplash', graded(own, SPRAY, 8, rounds=0), folder=FX)
