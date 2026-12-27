import { MOAT_AIR } from './preah-khan-moat-air.js';

// `shiftX`: where a layer's left edge stands on the screen with the camera at the zone's left wall
const layer = (name, parallax, shiftX, own) => ({
  ...{ name: `moat/${name}`, parallax, shiftX, anchor: 'zone', once: true, fade: true },
  ...own,
});

// far bank and water stand whole to a line behind the court's wall, which fills the screen when it is there
const TO_THE_COURT = { fade: false, endsAt: 910 };
// the storm comes up once the sun has stood in the gate's door, and has taken it whole before it would stand free past the gate
const STORM = [384, 476];
// what lies on the water rocks a pixel or two to and fro
const rocks = (amount, period, top = 0) => ({ top, amount, period });

// everything here is cut out of ChatGPT's painting of the moat (`pk_moat_painted.py`): no wash and no haze lies over it
export const MOAT_SCENE = {
  pool: 'moat',
  plate: { name: 'moat/evening', parallax: 0.03, shiftX: -84 },
  later: [{ name: 'court/storm-evening', parallax: 0.03, shiftX: -84, turn: STORM }],
  layers: [
    // the first of the water is on the far bank's own picture; each band of it from there on goes by faster. It lies before the
    // court's far wood (0.3), which comes in from the right while one still sees all of this
    layer('far-bank', 0.25, -61, {
      ...{ ...TO_THE_COURT, offsetY: 74 },
      ...{ order: 0.31, ripple: rocks(1, 150, 63) },
    }),
    layer('water-mid', 0.45, -118, { ...TO_THE_COURT, offsetY: 160 }),
    layer('water-near', 0.7, -184, { ...TO_THE_COURT, offsetY: 172 }),
    // the sun's own way over the water, under the sun wherever he goes, and gone with him under the storm
    layer('sun-path', 0.03, 261, {
      ...{ ...TO_THE_COURT, offsetY: 136, order: 0.71, ripple: rocks(1.4, 110) },
      fadeOut: STORM,
    }),
    layer('serpent-glass', 0.7, 94, {
      ...{ fade: false, offsetY: 174, order: 0.72, ripple: rocks(1.2, 80) },
    }),
    layer('serpent', 0.7, 94, { fade: false, offsetY: 45, order: 0.73 }),
    layer('lotus-bed', 0.7, 40, { fade: false, offsetY: 166, order: 0.74 }),
  ],
  fronts: [
    // the near quay's last ripples, over the sun's way on the lake: it would begin on one upright line
    layer('near-quay-ripples', 1, 84, { fade: false, offsetY: 199, uncut: true }),
    // what the water shows of the far quay and the steps, over the near water that would fade out across it and over the foot of the
    // court's stones, down to the water in their arch; before its first stone it runs out in ripples
    layer('far-quay-foot', 1, 455, { fade: false, offsetY: 200, uncut: true }),
    // lower than the raft's last log, as it goes by under it
    layer('lotus-front', 1.15, 105, { fade: false, offsetY: 200, uncut: true, bob: 1 }),
    // the other comes in as that one is gone, and lies before the part of the far quay that stands in the water
    layer('lotus-landing', 1.15, 585, { fade: false, offsetY: 195, uncut: true, bob: 1 }),
  ],
  ambient: MOAT_AIR,
  airBlend: 160,
};
