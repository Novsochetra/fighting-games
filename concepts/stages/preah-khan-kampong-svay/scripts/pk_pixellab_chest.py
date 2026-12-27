"""The chest Krut leaves in the court (`sprites/loot/pk-chest`), painted by PixelLab (`pixellab/chest`) after the wood and gold of the court's
own door: a temple's coffer with a lotus for a lock and lion's paws. Four frames: shut, rattling, opening and open.

    ~/flux3-env/bin/python pk_pixellab_chest.py
"""
from pk_pixellab_strips import SPRITES, coloured, inks, packed, painted

# the coins were painted in a yellow that burns out of the evening; they are taken to the gold of its bands
WOOD = inks('#1f1210', '#341c17', '#54301f', '#784627', '#9a6034', '#bd8148', '#6b5728', '#9c8038', '#cfac55', '#f3dd97', '#a8641c', '#d9952c', '#f3c449',
            '#fde78c')
# it was painted two rows over the foot of its canvas
FRAMES, STANDS = ('shut', 'rattles', 'opens', 'open'), (0, -2, 32, 30)

if __name__ == '__main__':
    packed('pk-chest', [coloured(painted(f'chest/{name}', STANDS), WOOD) for name in FRAMES], SPRITES.parent / 'loot')
