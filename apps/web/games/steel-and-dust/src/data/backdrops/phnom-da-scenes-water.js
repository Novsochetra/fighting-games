import { CANAL_SCENE } from './phnom-da-scene-canal.js';

const standing = (name, parallax, shiftX, extra = {}) => ({
  name,
  parallax,
  anchor: 'zone',
  shiftX,
  once: true,
  fade: true,
  ...extra,
});

const near = (name, parallax, shiftX, extra = {}) =>
  standing(name, parallax, shiftX, { ride: false, ...extra });

const front = (name, parallax, shiftX) => ({
  name,
  parallax,
  anchor: 'zone',
  shiftX,
  once: true,
  uncut: true,
});

// mid-road, where one zone's scene gives way to the next
const CUT = 1302;

// tall bamboo behind the road at the road's own pace, whole from top to foot at its column 160: the
// scenes meet behind it, so their far things never show through one another
const grove = (name) => ({
  name,
  parallax: 1,
  anchor: 'zone',
  shiftX: CUT - 160,
  once: true,
  uncut: true,
  order: 2,
  ride: false,
});

// from its waterline down a layer is only the picture of what stands above it
const water = (top, period = 90) => ({ ripple: { top, amount: 1, period } });

// the leaves and crowns of a layer, apart from the rest of it, bending right with the storm's wind:
// the higher, the more; laid just over the layer they stand in
const sway = (parallax, foot, amount) => ({
  order: parallax + 0.001,
  plume: { foot, lean: -1.5, sway: amount, period: 210 },
});

// the lit window of the house behind the market, clear of the landing's lantern, and the door and
// window of the one by the bridge
const HOUSE_LAMPS = [
  [355, 116],
  [978, 122],
  [1008, 124],
];

export const PHNOM_DA_WATER_SCENES = {
  fields: {
    plate: { name: 'fields-sky', parallax: 0.03, shiftX: 0 },
    grade: { multiply: ['pewter', 0.12], sun: ['pewterRim', 0.1, 'left'] },
    layers: [
      // the same sky once more, over the canal's own until the ferry is well out: the rain front
      // comes over the water, not over the road
      {
        name: 'fields-sky',
        parallax: 0.03,
        anchor: 'zone',
        shiftX: -21,
        once: true,
        uncut: true,
        fadeOut: [1700, 2060],
      },
      // torn low cloud goes over to the right before the still sky, a pixel in some twenty ticks
      { name: 'fields-scud', parallax: 0.05, anchor: 'zone', drift: 0.05, order: 0.04, fade: true },
      standing('fields-far', 0.1, -30, water(142, 110)),
      near('fields-paddies', 0.25, -75, water(166)),
      near('fields-groves', 0.25, -75, sway(0.25, 150, 2)),
      near('fields-banks', 0.45, -135, water(175, 76)),
      near('fields-fronds', 0.45, -135, sway(0.45, 172, 3)),
      grove('grove-levee'),
    ],
    cutAt: CUT,
    fronts: [front('fields-reeds', 1.3, -390)],
    ambient: [],
  },
  canal: CANAL_SCENE,
  village: {
    // the canal's sky, carried on: where the two cross their clouds lie on one another
    plate: { name: 'sky-rain', parallax: 0.03, shiftX: -56 },
    grade: { multiply: ['slate', 0.22] },
    layers: [
      // the storm a step nearer than over the canal's end, a step short of the quarry's
      standing('village-gloom', 0.04, -22, { order: 0.05 }),
      standing('village-far', 0.08, -43, water(151, 110)),
      // the storm's far curtains, blown to the right with the wind over the hill
      { name: 'rain-curtain', parallax: 0.07, anchor: 'zone', drift: 0.2, order: 0.2, fade: true },
      near('village-mid', 0.25, -134, water(165)),
      near('village-smoke', 0.45, -241, {
        order: 0.44,
        plume: { foot: 96, lean: -5, sway: 2, period: 320 },
      }),
      // the crowns among the houses, behind them, bending with the storm
      near('village-fronds', 0.45, -241, {
        order: 0.445,
        plume: { foot: 174, lean: -6, sway: 6, period: 190 },
      }),
      near('village-houses', 0.45, -241, { ...water(188, 76), lights: HOUSE_LAMPS }),
      near('village-near', 0.6, -321, water(204, 70)),
      grove('grove-bridge'),
    ],
    cutAt: CUT,
    fronts: [front('village-front', 1.3, -695)],
    ambient: [],
  },
};
