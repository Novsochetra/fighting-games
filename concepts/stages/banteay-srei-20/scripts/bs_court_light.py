"""Round 2, the court's dawn moving forward: after the terraces' clear morning the court's sky was
darker (dark teal, brown cloud), so the dawn ran backwards at the last step. The court's sky is
recoloured from the same painting to pale blue overhead and gold at the horizon, its clouds peach
lit from below; the three towers get the low sun's rose-gold rim on their right edges.

    back-court      the court's sky plate, pale blue to gold, the sun white-gold right of middle
    court-towers    the towers warmed to rose, a rose-gold rim stepped in from every right edge
    fx/sun-fan      the rays when the king falls, fanning from the low sun on the right down-left
                    over the court (the old fan leaned from the upper left down to the gong)
    fx/day-wash     the first full daylight over the sky and the towers once he is down
"""
import numpy as np
from PIL import Image

from bs_art import array, fold, picture, rimmed, save, toward
from bs_cut import painting
from bs_fx import SUN, light

SKY_TOP = (146, 194, 216)
SKY_MID = (232, 226, 196)
SKY_LOW = (255, 214, 150)
# cloud and horizon tones by lightness: rose shade, coral, peach, gold, cream, white-gold
WARM = [(0.0, (122, 72, 64)), (0.28, (204, 122, 90)), (0.45, (240, 170, 116)),
        (0.62, (250, 196, 138)), (0.8, (255, 228, 178)), (1.0, (255, 248, 226))]


def warm_map(lightness):
    stops = np.array([stop for stop, _ in WARM])
    colours = np.array([colour for _, colour in WARM], dtype=float)

    return np.stack([np.interp(lightness, stops, colours[:, i]) for i in range(3)], axis=-1)


def sky_at(rows, height):
    share = np.clip(rows / (height * 0.62), 0, 1)[:, None]
    upper = np.array(SKY_TOP) + (np.array(SKY_MID) - SKY_TOP) * np.clip(share * 1.6, 0, 1)

    return upper + (np.array(SKY_LOW) - upper) * np.clip(share * 1.6 - 0.6, 0, 1)


def court_sky():
    image = painting('bs-sky-court').resize((504, 216), Image.Resampling.LANCZOS)
    values = array(image)
    red, blue = values[..., 0], values[..., 2]
    lightness = values.mean(axis=2) / 255
    blue_share = np.clip((blue - red + 10) / 40, 0, 1)[..., None]
    sky = sky_at(np.arange(values.shape[0]), values.shape[0])[:, None, :]
    sky = sky * (0.9 + 0.5 * (lightness[..., None] - lightness.mean()))
    warm = warm_map(np.clip(lightness * 1.25, 0, 1))
    out = blue_share * sky + (1 - blue_share) * warm

    return fold(picture(out, 'RGB').convert('RGBA'), 56).convert('RGB')


def rim_towers():
    from bs_layers_inner import court_layers

    # the backlit stone warmed from grey-umber to rose, then the sun's rim stepped in from the edge
    towers = toward(court_layers()['court-towers'], (176, 98, 82), 0.28)
    for width, strength in ((4, 0.22), (2, 0.4), (1, 0.75)):
        towers = rimmed(towers, (255, 198, 140), width, strength)

    return towers


def sun_fan(width=300, height=150, apex=(296, 34)):
    # seven rays out of the sun's point, from a little over level to well down onto the paving,
    # each fading as it goes, their edges left to the dither
    ys, xs = np.mgrid[0:height, 0:width]
    dx, dy = apex[0] - xs, ys - apex[1]
    angle = np.degrees(np.arctan2(dy, np.maximum(dx, 1e-3)))
    reach = np.hypot(dx, dy) / width
    cover = np.zeros((height, width))
    for ray, (centre, spread, strength) in enumerate(
        [(-6, 2.2, 0.6), (1, 3.5, 0.9), (7, 2.0, 0.7), (12, 4.0, 1.0), (18, 2.5, 0.75), (24, 3.5, 0.85), (31, 2.5, 0.6)]
    ):
        cover = np.maximum(cover, strength * np.clip(1 - np.abs(angle - centre) / spread, 0, 1))

    fade = np.clip(1 - reach, 0, 1) ** 1.2 * np.clip(reach * 6, 0, 1)

    return light(cover * fade * (dx > 0), (255, 226, 168), 0.75)


def day_wash(width=420, height=170, centre=(330, 100)):
    # the morning over the whole sky: strongest round the sun, still there at the far left
    ys, xs = np.mgrid[0:height, 0:width]
    distance = np.hypot((xs - centre[0]) / width, (ys - centre[1]) / (height * 0.8))

    return light(np.clip(1 - distance, 0, 1) ** 1.4, SUN, 0.5)


if __name__ == '__main__':
    save(court_sky(), 'back-court.png')
    save(rim_towers(), 'court-towers.png')
    save(sun_fan(), 'fx/sun-fan.png')
    save(day_wash(), 'fx/day-wash.png')
    print('back-court, court-towers, fx/sun-fan, fx/day-wash')
