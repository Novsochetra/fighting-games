// the sea is its own strip, drawn after the ground and the fighters, so a body that falls in
// sinks behind it
import { COVE_GLOW, COVE_SWELL, HILL_GLOW } from './koh-rong-glow.js';
import { VILLAGE_LAMPS } from './koh-rong-lamps.js';
import { BEACH_GLOW, SAND_END } from './koh-rong-dusk.js';
import { PIER_GLOW, VILLAGE_GLOW, lights, sprite } from './koh-rong-lights.js';

const sea = (strip, from, to) => ({
  kind: 'seaStrip',
  plane: 'front',
  sprite: strip,
  from,
  to,
  surface: 196,
  drift: 0.1,
});

// each far strip is one painting a screen and a third wide, laid from its zone's left edge so the
// whole zone passes over one copy of it
const far = (name, shiftX = 0) => ({ name, parallax: 0.12, anchor: 'zone', shiftX, fade: true });

// the far lighthouse's beam ends where the scene its tower stands in is cut, never turning on in
// the sky past it (round 4, row 8)
const withTower = (effect) =>
  effect.kind === 'beamSweep' ? { ...effect, withLayers: true } : effect;

const SWELL = { reach: 4, period: 110, rise: 4 };
const swelling = (effect) =>
  effect.kind === 'seaStrip' ? { ...effect, turnSwash: SWELL } : effect;

const SWELL_UPLIGHT = lights(
  [70, 150, 230, 300].map((x, i) => ({
    ...sprite('soft-glow', [x, 176], 0.55),
    width: 96,
    height: 44,
    pulse: SWELL.period + i * 7,
  })),
);

export const KOH_RONG_SCENES = {
  beach: {
    plate: { name: 'back-dusk', parallax: 0.03 },
    grade: { multiply: ['dusk', 0.12], fadeOver: 384, fadeTint: ['blueHour', 0.45] },
    // the beach's scene gives way to the village's behind the leaning casuarina on the strand's
    // end, the two trading pixels across 64 px left of its trunk, so no strip of the beach's pale
    // sea stands beside the trunk (round 3, row 9); its sea hands over the same way
    cutAt: 1170,
    cutBlend: 64,
    airBlend: 160,
    layers: [
      far('beach-far'),
      { name: 'beach-mid', parallax: 0.25, fade: true, ride: false },
      { name: 'beach-near', parallax: 0.45, fade: true, ride: false },
    ],
    fronts: [{ name: 'beach-front', parallax: 1.3 }],
    ambient: [
      // the open sea starts where the strand runs down into it (the designer's `sand-end` at
      // 1200), its edge along the sand's slope, so the surf rises and falls on the sand
      { ...sea('sea-dusk', 1200, 1460), swash: { reach: 3, period: 160 }, shore: SAND_END },
      ...BEACH_GLOW,
    ],
  },
  village: {
    plate: { name: 'back-bluehour', parallax: 0.03 },
    grade: { multiply: ['blueHour', 0.14] },
    cutAt: 1200,
    cutBlend: 96,
    airBlend: 160,
    layers: [far('village-far'), { name: 'village-mid', parallax: 0.25, fade: true, ride: false }],
    fronts: [{ name: 'timber-front', parallax: 1.3 }],
    ambient: [sea('sea-night', -300, 1460), ...VILLAGE_GLOW.map(withTower), VILLAGE_LAMPS],
    // the raiders' desert tan cooled into the blue hour, more under the moon
    enemyTint: ['moonlit', 0.2],
  },
  pier: {
    // the moon off the hero's column, left of the screen's middle
    plate: { name: 'back-moon', parallax: 0.03, shiftX: -60 },
    grade: { multiply: ['moon', 0.16] },
    layers: [
      // its far headland gives way before the hill, whose sky it stood in with its lighthouse; the
      // bay sinks away under the hoist as it climbs (round 5, row 12)
      { ...far('pier-far'), fadeOut: [700, 1000], rideSinkY: 48 },
      {
        name: 'pier-near',
        parallax: 0.45,
        fade: true,
        ride: false,
        lights: [
          [603, 134],
          [629, 134],
          [423, 170],
        ],
      },
    ],
    fronts: [{ name: 'timber-front', parallax: 1.3, shiftX: 420 }],
    ambient: [sea('sea-night', -300, 960), ...PIER_GLOW.map(withTower)],
    enemyTint: ['moonlit', 0.28],
  },
  hill: {
    // its moon where the pier's stood as the hoist set off, so the two skies cross-fade on one moon
    plate: { name: 'back-moon', parallax: 0.03, shiftX: -78 },
    grade: { multiply: ['moon', 0.16] },
    layers: [
      // its soft left edge (16 columns) off the screen, where the hoist's sky showed through it as
      // a pale bar on the ride's last stretch (round 4, row 11)
      far('hill-far', -16),
      { name: 'hill-mid', parallax: 0.25, fade: true, ride: false },
      { name: 'hill-near', parallax: 0.45, fade: true, ride: false },
    ],
    fronts: [{ name: 'hill-front', parallax: 1.3 }],
    ambient: HILL_GLOW,
    enemyTint: ['moonlit', 0.28],
    // a raider down in the gully (under the bridge) or the hollow (under the slab) stands as a
    // dark silhouette, outlined, against the grotto rock the designer lit behind him (round 10,
    // row 0): a pale lift met the lit rock halfway and read less
    sunkTint: {
      tint: ['shade', 0.6],
      rim: 'shade',
      spans: [
        [352, 464],
        [784, 864],
      ],
    },
  },
  cove: {
    // a little lower, so the moon is clear of the score
    plate: { name: 'back-cove', parallax: 0.03, offsetY: 18 },
    layers: [{ name: 'cove-arch', parallax: 0.6, anchor: 'zone', shiftX: -28 }],
    fronts: [],
    ambient: [{ ...sea('sea-night', -300, 700), turnSwash: SWELL }, ...COVE_GLOW.map(swelling)],
    grade: {
      multiply: ['moon', 0.14],
      // a blue lift over everything, the hull and the fighters with it; no sun, whose columns
      // stood as blocks along the screen's top
      phaseTwo: { multiply: ['coveGlow', 0.2] },
    },
    phaseTwo: [...COVE_SWELL, SWELL_UPLIGHT],
    // the grey stand-in turned old brass, his shading kept, so he stands apart from the grey-blue
    // cliff and the teal night behind him
    enemyTint: ['brass', 0.5, 'color'],
    // and his raiders a pale moonlit lift, so they stand off the dark stern and hull
    raiderTint: ['moonlit', 0.35, 'screen'],
  },
};
