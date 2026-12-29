"""The hill of the five towers as the bridge sees it, `hill-br-1` to `hill-br-12`: the twelve nearer
steps of pb_layers_day_hill, in this hour's light and over this river. The low sun warms what faces it."""
import numpy as np
from PIL import Image

import pb_layers_day_hill as river_hill
from pb_art import save
from pb_layers_day_kit import LIGHT, folded, mix, ramp, rgb
from pb_zone_bridge_sky import WATER as DEPTHS

FAR_AIR = '#a8c2b4'
SUN, COOL = '#ffdf9c', '#3f6a70'


def sunlit(picture, share=0.26):
    """Lit faces lean to gold, shaded ones to teal, by how light they are painted."""
    values = np.asarray(picture).astype(float)
    light = (values[..., :3] @ LIGHT)[..., None]
    up, down = np.clip((light - 120) / 90, 0, 1), np.clip((96 - light) / 70, 0, 1)
    warm = mix(values[..., :3], rgb(SUN) * np.clip(light * 1.06, 0, 255) / (rgb(SUN) @ LIGHT), up * share * 1.6)
    values[..., :3] = mix(warm, rgb(COOL) * light / (rgb(COOL) @ LIGHT), down * share)

    return folded(Image.fromarray(np.clip(values, 0, 255).round().astype(np.uint8), 'RGBA'), 40)


def steps():
    river_hill.WATER, river_hill.BLUE = ramp(DEPTHS), FAR_AIR
    peak = river_hill.peak
    river_hill.peak = lambda width, share: sunlit(peak(width, share * 0.9))

    for step in range(1, len(river_hill.WIDTHS)):
        save(river_hill.hill(step), f'hill-br-{step}.png')


if __name__ == '__main__':
    steps()
