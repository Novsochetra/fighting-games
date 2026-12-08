import { JOIN, MOAT_MID, PYRAMID } from './koh-ker-layers.js';
import { ROAD_AIR, TIERS_LIFE, stormEdge, stormWind } from './koh-ker-weather.js';

// each Koh Ker zone's own scene, in assets/backdrops/koh-ker/: its sky plate, the layers behind
// the fight and before it, its air and its grade. One sun, on the upper left behind the hero, its
// glow along the screen's left edge; the storm comes in from the right as the heroes climb
// (build spec 0.4, concepts/stages/koh-ker/build-spec.md)
export const KOH_KER_SCENES = {
  road: {
    plate: { name: 'back-road', parallax: 0.03 },
    grade: { multiply: ['roadWash', 0.1], sun: ['greenGold', 0.08, 'left'] },
    layers: [
      { name: 'road-far', parallax: 0.12, shiftX: -80, fade: true },
      { name: 'road-mid', parallax: 0.25, shiftX: -46, fade: true },
    ],
    fronts: [
      { name: 'road-canopy', parallax: 1.2, shiftX: 150 },
      // sunk so only the top of its mossy log shows at the screen's foot
      { name: 'road-front', parallax: 1.3, anchor: 'zone', shiftX: -300, offsetY: 14 },
      // two forest giants where the leaves end: the road's scene stops behind them (`cutAt`)
      { name: 'road-join', parallax: 1, anchor: 'zone', shiftX: 944, once: true, ...JOIN },
    ],
    cutAt: 1004,
    ambient: ROAD_AIR,
  },
  moat: {
    plate: { name: 'back-moat', parallax: 0.03 },
    // every zone's scenery stops at its own end (the road's behind its giants), so none of it shows
    // behind the next zone's first screen: the moat's water would lie on the Lower Tiers' first
    // terrace, the Lower Tiers' wall behind the Upper Tiers'
    cutAt: 1344,
    grade: { multiply: ['moatWash', 0.06], sun: ['whiteGold', 0.1, 'left'] },
    // the whole pyramid across the water, the far bank's ruins on their reflections, and the moat
    // reaching back to them; the Red Gate's jambs stand before the fighters passing through it
    layers: [
      { name: 'moat-pyramid', ...PYRAMID },
      { name: 'moat-water', parallax: 0.6, shiftX: -100, fade: true, ride: false },
      { name: 'moat-mid', ...MOAT_MID },
      // the pyramid and the far bank's ruins mirrored on the water, over it
      { name: 'moat-pyramid-glass', ...PYRAMID, order: 0.61 },
      { name: 'moat-mid-glass', ...MOAT_MID, order: 0.62 },
    ],
    fronts: [
      { name: 'moat-gate-front', parallax: 1, anchor: 'zone' },
      { name: 'moat-front', parallax: 1.3, anchor: 'zone', shiftX: -300 },
    ],
    ambient: [
      { kind: 'glints', plane: 'back', top: 152, bottom: 180, count: 18, ride: false },
      { kind: 'glints', plane: 'front', top: 198, bottom: 214, count: 12 },
      // the iron fire baskets either side of the Red Gate's doorway
      {
        kind: 'flames',
        plane: 'back',
        emitters: [965, 1014].map((x) => ({ x, y: 104 })),
        drift: 1,
        size: 8,
        round: true,
        // the baskets sink away with the court on the hoist, so their flames go with it
        ride: false,
      },
      { kind: 'mist', plane: 'back', y: 146, height: 12, drift: 0.15, strength: 0.6, ride: false },
      { kind: 'butterflies', plane: 'back', count: 6, top: 150, bottom: 190, drift: 0.8 },
      { kind: 'birds', plane: 'back', period: 1400, y: 40 },
      { kind: 'motes', plane: 'back', count: 8, drift: 0.3, top: 60, bottom: 170 },
    ],
  },
  tiers: {
    cutAt: 1152,
    plate: { name: 'back-tiers', parallax: 0.03 },
    grade: { multiply: ['tiersWash', 0.08], sun: ['whiteGold', 0.14, 'left'] },
    // the treetops at eye level, the next tier up as a wall over the terraces and the one above it
    // paler and bluish, then the sky
    layers: [
      { name: 'tiers-canopy', parallax: 0.2, fade: true },
      { name: 'tiers-far', parallax: 0.7, fade: true, ride: false },
      { name: 'tiers-wall', parallax: 0.85, fade: true, ride: false },
    ],
    // treetops rising from the screen's foot all along the terraces: they are at the trees' height
    fronts: [{ name: 'tiers-treetops', parallax: 1.3, offsetY: 188 }],
    ambient: [
      { kind: 'motes', plane: 'back', count: 10, drift: 0.3, top: 40, bottom: 170 },
      { kind: 'birds', plane: 'back', period: 900, y: 30 },
      { kind: 'butterflies', plane: 'back', count: 3, top: 100, bottom: 170, drift: 0.5 },
      ...TIERS_LIFE,
    ],
  },
  upper: {
    cutAt: 1152,
    plate: { name: 'back-storm', parallax: 0.03 },
    grade: { multiply: ['stormWash', 0.22], sun: ['paleGold', 0.16, 'left'] },
    // the forest a flat sea far below, a far bleached tier, and the storm over all of it
    layers: [
      { name: 'upper-canopy', parallax: 0.1, fade: true },
      { name: 'upper-far', parallax: 0.8, fade: true, ride: false },
    ],
    fronts: [{ name: 'upper-front', parallax: 1.3, shiftX: -300 }],
    ambient: [
      ...stormWind({ leaves: 14, streaks: 10, speed: 1.6 }),
      ...stormEdge(152),
      // the raiders' iron-tipped mast hums, glows and takes a bolt
      { kind: 'strike', plane: 'back', x: 620, y: 60, period: 600, hum: 90 },
      { kind: 'birds', plane: 'back', period: 500, y: 40 },
      { kind: 'motes', plane: 'front', count: 8, drift: 2, top: 60, bottom: 180 },
    ],
  },
  summit: {
    plate: { name: 'back-storm', parallax: 0.03 },
    grade: {
      multiply: ['summitWash', 0.28],
      sun: ['paleGold', 0.18, 'left'],
      phaseTwo: { multiply: ['rainWash', 0.4], sun: ['paleGold', 0.06, 'left'] },
    },
    layers: [{ name: 'summit-canopy', parallax: 0.08, fade: true }],
    fronts: [
      { name: 'summit-crane-front', parallax: 1, anchor: 'zone' },
      { name: 'summit-front', parallax: 1.3, shiftX: -300 },
    ],
    ambient: [
      ...stormWind({ leaves: 10, streaks: 16, speed: 2.2 }),
      ...stormEdge(168, { height: 110, alpha: 0.3 }),
      { kind: 'mist', plane: 'back', y: 170, height: 20, drift: -0.8, strength: 0.3 },
    ],
    // as Me Thmor turns the storm breaks: rain slanting left behind and before the fight,
    // splashing on the wet paving, and bolts on the crane's iron-tipped mast that crawl down its chain
    phaseTwo: [
      { kind: 'rain', plane: 'back', count: 110, speed: 2.8, length: 7, drift: 1, alpha: 0.5 },
      { kind: 'rain', plane: 'front', count: 60, speed: 4.4, length: 11, drift: 1.2, alpha: 0.7 },
      { kind: 'sheen', plane: 'back', y: 168, height: 2, alpha: 0.35 },
      { kind: 'splashes', plane: 'front', y: 168, perSecond: 9 },
      {
        kind: 'strike',
        plane: 'over',
        x: 257,
        y: 16,
        period: 300,
        hum: 60,
        crawl: { x: 193, from: 62, to: 112 },
      },
    ],
    // when he is down the sun breaks through from the upper left in a fan
    afterBoss: [
      {
        kind: 'shafts',
        plane: 'back',
        world: true,
        slope: 0.5,
        fade: [0.35, 0.1],
        shafts: [
          { x: 20, width: 26, floor: 168 },
          { x: 90, width: 20, floor: 168 },
          { x: 150, width: 16, floor: 168 },
        ],
      },
    ],
  },
};
