import { ledge, rope, swift, swiftNiche, wall } from './koh-ker-shaft.js';

// the three rides up Koh Ker (src/render/ride/): the raiders' treadwheel hoist from the moat's
// inner court up the pyramid's first wall, and twice the looted pedestal on a derrick's hook, up
// the bare tiers into the storm and the short last lift to the summit. A shaft layer's `from` is how
// far above the zone left it starts; the wall fills the right of the screen and the open air on
// the left shows the sea of treetops sinking away under the heroes: it starts with its crowns at
// the screen's foot and only sinks, so its own foot is never seen

// the pyramid's first wall and the hoist's towers already stand on the Moat's last screen
// (`court-shaft` and the rest in its dress), their feet on its lower step under the court's walk
// line: the ride's copies start where those stand, so nothing appears as it sets off
const COURT = -136;

// the storm's first drops and a flash in the far cloud, over the last two rides
const STORM_AIR = {
  kind: 'cloudFlash',
  plane: 'front',
  period: 240,
  x: 0,
  y: 0,
  width: 384,
  height: 90,
  alpha: 0.25,
  wash: 0.03,
};

// on the pedestal the wind gets up a third of the way, leaves streaming left, and the cloud flashes
// once near the top
const PEDESTAL_AIR = [
  {
    kind: 'leaves',
    plane: 'front',
    count: 12,
    wind: -1.4,
    drift: 0,
    fleck: true,
    during: [0.35, 1],
  },
  { ...STORM_AIR, period: 40, alpha: 0.35, during: [0.82, 0.9] },
];

export const KOH_KER_RIDES = {
  hoist: {
    carrier: {
      name: 'hoist-deck',
      lit: 'hoist-deck',
      top: 65,
      ropes: [42, 58],
      dust: true,
      ropeSway: 1,
    },
    cue: 'light',
    openAir: true,
    kitCourses: 4,
    carryFronts: true,
    carryLayers: true,
    // the moat's sky gives way to the tiers' early, before its gate and water sink past
    skyFade: [0.02, 0.22],
    shaft: {
      height: 1100,
      endsAtArrival: true,
      layers: [
        { name: 'ride-canopy', parallax: 0.2, from: -577 },
        ...wall(['shaft-low', 'shaft-low', 'shaft-low'], COURT),
        ledge(385, 300),
        ...swiftNiche(715, 332),
        { name: 'shaft-tower-left', x: 118, from: COURT, repeat: true },
        { name: 'shaft-tower-right', x: 236, from: COURT, repeat: true },
        { name: 'dress/shaft-tower-foot', x: 116, from: COURT },
        { name: 'dress/shaft-tower-foot', x: 234, from: COURT + 16 },
        // the last boughs of the forest close in at the screen's edges, parakeets cross
        { name: 'ride-parakeets', parallax: 1.3, from: 380, x: 60, front: true },
        { name: 'ride-boughs', parallax: 1.2, from: 250, front: true },
        ...[16, 330].flatMap((x) => [
          { name: 'shaft-posts-near', x, parallax: 1.15, repeat: true, front: true },
          // the stack of eight posts on a timber sill and topped by the hoist head's timber
          ...[-11, 8 * 143 - 3].map((from) => ({
            name: 'dress/shaft-post-cap',
            x: x - 4,
            from,
            parallax: 1.15,
            front: true,
          })),
        ]),
      ],
    },
  },
  pedestal: {
    carrier: {
      name: 'pedestal',
      lit: 'pedestal',
      top: 30,
      ropes: [43],
      sway: { amount: 2, period: 110 },
      ropeSway: 2,
    },
    cue: 'light',
    openAir: true,
    kitCourses: 4,
    carryFronts: true,
    carryLayers: true,
    // the storm's sky (its pale foot) comes in only as the next terrace does
    skyFade: [0.8, 0.98],
    ambient: [STORM_AIR, ...PEDESTAL_AIR],
    shaft: {
      height: 1200,
      endsAtArrival: true,
      layers: [
        { name: 'ride-canopy', parallax: 0.15, from: -537 },
        // the wall already stands behind the crane yard on the Lower Tiers' last screen, its
        // foot under the terrace's walk line (`tier-shaft` in its dress)
        ...wall(['shaft-low', 'shaft-low', 'shaft-high', 'shaft-high'], -120),
        rope(217, 330),
        ledge(720, 300),
        // halfway up a pair of swifts leaves the wall, and three more cross it near the top
        ...[
          [600, 300],
          [614, 326],
        ].map(([from, x]) => swift(from, x, { at: -40, dx: -1.4, dy: -0.5 })),
        ...[
          [924, 320],
          [936, 344],
          [914, 362],
        ].map(([from, x]) => swift(from, x, { at: -40, dx: -1.5, dy: -0.6 })),
      ],
    },
  },
  pedestalTop: {
    carrier: {
      name: 'pedestal',
      lit: 'pedestal',
      top: 30,
      ropes: [43],
      sway: { amount: 3, period: 90 },
      ropeSway: 2,
    },
    cue: 'light',
    openAir: true,
    kitCourses: 4,
    carryFronts: true,
    carryLayers: true,
    ambient: [
      STORM_AIR,
      { kind: 'rain', plane: 'front', count: 40, speed: 3.6, length: 8, drift: 0, alpha: 0.5 },
    ],
    shaft: {
      height: 560,
      endsAtArrival: true,
      // as it does behind the Upper Tiers' last terrace (`top-shaft` in its dress)
      layers: [...wall(['shaft-high', 'shaft-high'], -120), rope(217, 330)],
    },
  },
};
