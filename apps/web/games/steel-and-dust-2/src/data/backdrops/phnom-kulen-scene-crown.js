import { CROWN_AIR, DUSK_HAZE, FIRST_STARS } from './phnom-kulen-air-crown.js';
import { ROCK_ORDER, kulenScene, withAirBehind } from './phnom-kulen-scene-make.js';

const { standing, halfWay, far } = kulenScene({ left: -296, art: 'crown' });

const HALF_WAY = [
  ['dusk-rib', 60, 83],
  ['dusk-stones', 180, 146],
  ['dusk-rib-bent-turned', 330, 101],
  ['dusk-rib-turned', 560, 83],
];

// the nearest last
const BEHIND = [
  ['rib', 100, 66],
  ['ship', 392, 41],
  ['hatch', 790, 128],
  ['rib-turned', 990, 50],
  ['beam-short', 300, 163],
  ['beam-short-turned', 664, 163],
];

export const CROWN_SCENE = {
  plate: far({ parallax: 0.028, shiftX: -12 }),
  layers: [
    ...withAirBehind(halfWay(HALF_WAY), FIRST_STARS),
    ...withAirBehind(standing(BEHIND), DUSK_HAZE),
    ...standing([['floor', 0, 0]], { order: ROCK_ORDER }),
  ],
  fronts: [],
  ambient: CROWN_AIR,
  airBlend: 160,
};
