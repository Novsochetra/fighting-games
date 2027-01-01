import { BEHIND_THE_BANK, BEHIND_THE_TREES, ROAD_AIR } from './banteay-srei-dawn-air-road.js';

// the camera's offset into the zone as its scene first shows: the road starts 300 before it
const LEAD = 300;

// a picture whose column 0 is at the screen's left as the road starts
const plain = (name, parallax, extra = {}) => ({
  name: `road-${name}`,
  parallax,
  anchor: 'zone',
  shiftX: -LEAD * parallax,
  once: true,
  fade: true,
  ...extra,
});

// the boxes of each picture where the wind goes through the leaves
const MIDDLE_CROWNS = [
  [429, 66, 84, 50],
  [494, 92, 76, 70],
];
const CROWNS = [
  [182, 12, 92, 82],
  [437, 98, 78, 50],
];

export const ROAD_SCENE = {
  plate: { name: 'road-plate', parallax: 0.03, shiftX: -6 },
  layers: [
    plain('haze', 0.07),
    plain('far', 0.13),
    plain('field', 0.3),
    plain('middle', 0.5, { stir: MIDDLE_CROWNS, airBehind: BEHIND_THE_BANK }),
    plain('trees', 1, { stir: CROWNS, airBehind: BEHIND_THE_TREES }),
  ],
  fronts: [plain('front', 1.2)],
  ambient: ROAD_AIR,
  airBlend: 160,
};
