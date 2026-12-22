import { hoistFlood, UNDER } from './phnom-da-hoist-flood.js';
import { byDeck, playing, playingFx, sinking } from './phnom-da-ride-layers.js';

// the hoist's ride scrolls a screen and its shaft; its layers stand by the deck's middle, on the
// screen's column 80 as it arrives, and go across the screen with it
const SHAFT = 930;
const DECK = 80;

const at = byDeck(DECK);
const under = sinking({ travel: 216 + SHAFT, last: 60, over: 12 });

export const PD_HOIST = {
  carrier: {
    name: 'ride/hoist',
    lit: 'ride/hoist-lit',
    top: 76,
    ropes: [58],
    rope: 'ride/hoist-rope',
    ropeTop: 50,
    sway: { amount: 1, period: 140 },
    alight: 0.62,
    glows: [{ name: 'halo-lamp', at: [103, 38], size: [90, 90], alpha: 0.5 }],
  },
  cue: 'light',
  lotus: false,
  carryFronts: true,
  daylight: false,
  ambient: [
    { kind: 'rain', plane: 'front', count: 16, speed: 4, length: 9, drift: 0, during: [0.6, 0.72] },
    {
      kind: 'rain',
      plane: 'front',
      count: 40,
      speed: 4,
      length: 9,
      drift: 0,
      during: [0.72, 1.01],
    },
  ],
  shaft: {
    height: SHAFT,
    seams: false,
    layers: [
      // the great drain the terraces stand on, through the place where their brick has come down
      at(74, { ...playing('hoist-hall', 9), from: 470, parallax: 0.75 }),
      at(-276, {
        name: 'ride/hoist-shaft',
        lights: [
          [425, 459],
          [166, 455],
        ],
      }),
      at(-70, { name: 'ride/hoist-guide', repeat: true }),
      at(58, { name: 'ride/hoist-guide', repeat: true }),
      at(-119, { ...playingFx('flame-torch', 6), from: 468 }),
      at(-76, { name: 'ride/hoist-line', from: 718, parallax: 2 }),
      at(-87, { name: 'ride/hoist-weight', from: 688, parallax: 2 }),
      at(-98, { ...playingFx('runoff-48'), from: 786 }),
      at(78, { ...playingFx('runoff-64'), from: 786 }),
      // the cave's roof going on up: the day's cleft, the shaft's own mouth, the poles' last sockets
      at(-276, { name: 'ride/cave-roof', join: true }),
      // the flood breaks in under the well and falls into what has already come up
      at(67, { ...playingFx('ledge'), from: 241, fade: [0.05, 0.06, 2, 3] }),
      at(48, { ...playing('hoist-fall'), from: -120, join: true, fade: [0.015, 0.06, 2, 3] }),
      at(48, {
        ...playingFx('froth-52'),
        parallax: 0,
        from: -(UNDER + 3),
        join: true,
        fade: [0.08, 0.1, 0.37, 0.38],
      }),
      at(-20, { ...playing('bats', 4), x: 40, from: -412, parallax: -2.2, front: true }),
      at(20, { ...playing('bats', 4), x: 130, from: -520, parallax: -2.6, front: true }),
      at(-104, { ...playing('stones', 6), from: 1500, parallax: 3.6, front: true }),
      { name: 'ride/near-lip', from: 130, parallax: 1.3, front: true },
      { name: 'ride/near-roots', x: 246, from: 800, parallax: 1.35, front: true },
      // the broken wall the terrace's water lies behind, brimming over it
      ...under(at(-276, { name: 'ride/hoist-bed', from: SHAFT - 61, join: true })),
      ...under(at(-276, { ...playing('hoist-weir', 4), from: SHAFT - 113, join: true })),
      ...hoistFlood(216 + SHAFT),
    ],
  },
};
