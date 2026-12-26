"""The dark that comes back over a lamp's light on the painted wall of the Passages while hers is near
(`fx/pass-gloom-0..2.png`, the lightest first), laid on by `multiply`: white where it changes nothing."""
import numpy as np
from PIL import Image

ART = 'apps/web/games/steel-and-dust-2/assets/backdrops/beng-mealea/fx'
SIZE, STEPS = 112, 6
# what is left of the wall's light beside the wick, the lightest round first
LEFT_OVER = [(0.86, 0.87, 0.93), (0.66, 0.69, 0.8), (0.46, 0.5, 0.66)]


def main():
    across = np.arange(SIZE) - SIZE / 2 + 0.5
    far = np.hypot(across[None], across[:, None]) / (SIZE / 2)
    share = np.clip(1 - far, 0, 1) ** 0.7
    # in rings of one tone, as the light is painted
    share = np.round(share * STEPS) / STEPS
    for index, left in enumerate(LEFT_OVER):
        tone = 1 - share[..., None] * (1 - np.array(left))
        Image.fromarray((tone * 255).round().astype('uint8')).save(f'{ART}/pass-gloom-{index}.png', optimize=True)


if __name__ == '__main__':
    main()
