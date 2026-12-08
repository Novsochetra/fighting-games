import { EDGE_ROAD, hawk, wind } from './preah-vihear-weather.js';

// each Preah Vihear zone's own scene, in assets/backdrops/preah-vihear/: its sky plate, the
// layers behind the fight and before it, its own air and its grade (src/render/scene/). One sun,
// on the right, lower and redder as the heroes climb. A slow layer starts left of the screen
// (`shiftX`) so its thinned end never shows over the sky, the far ridges sink as the heroes climb
// (`sinkY`), the climb the camera does not make, and the layers of the two zones walked between
// cross-fade with their plates (`fade`)
export const PREAH_VIHEAR_SCENES = {
  foot: {
    plate: { name: 'back-foot', parallax: 0.03 },
    grade: { sun: ['amber', 0.08] },
    layers: [
      { name: 'wisps-foot', parallax: 0.04, drift: 0.15, fade: true },
      { name: 'foot-far', parallax: 0.12, shiftX: -200 },
      { name: 'foot-mid', parallax: 0.28, shiftX: -66 },
      { name: 'foot-near', parallax: 0.6, shiftX: 108 },
    ],
    fronts: [{ name: 'foot-front', parallax: 1.3 }],
    ambient: [
      {
        // three wide shafts standing on the path and the bank, each landing in a lit pool with its
        // own motes, breathing on its own beat
        kind: 'shafts',
        plane: 'back',
        world: true,
        fade: [0.22, 0.08],
        shafts: [
          { x: 70, width: 14, floor: 184 },
          { x: 150, width: 20, floor: 176 },
          { x: 262, width: 12, floor: 168 },
        ],
        slope: -0.3,
      },
      { kind: 'motes', plane: 'back', count: 30, drift: 0.3, top: 50, bottom: 176 },
      { kind: 'motes', plane: 'front', count: 12, drift: 1.1, top: 40, bottom: 190 },
      { kind: 'butterflies', plane: 'back', count: 7, top: 120, bottom: 180, drift: 0.6 },
      { kind: 'birds', plane: 'back', period: 1200, y: 30 },
      { kind: 'leaves', plane: 'front', count: 7, drift: 1.0, wind: 0.15, fleck: true },
    ],
  },
  stairs: {
    plate: { name: 'back-ridge', parallax: 0.03, offsetY: -10 },
    grade: { multiply: ['stairsWash', 0.18], sun: ['orange', 0.12] },
    layers: [
      { name: 'wisps-ridge', parallax: 0.04, drift: 0.2, fade: true },
      { name: 'wisps-foot', parallax: 0.07, drift: 0.45, offsetY: 30, fade: true },
      { name: 'stairs-far', parallax: 0.1, offsetY: -34, sinkY: 100, shiftX: -30, fade: true },
      { name: 'cloud-shadows', parallax: 0.1, offsetY: -20, drift: 0.2, fade: true },
      { name: 'stairs-mid', parallax: 0.28, offsetY: 2, shiftX: -30, fade: true },
    ],
    fronts: [
      { name: 'stairs-pillars', parallax: 1.2 },
      { name: 'stairs-front', parallax: 1.3 },
    ],
    ambient: [
      hawk(300, 50, 30),
      ...wind({ leaves: 8, petals: 12, streaks: 0, speed: 0.6 }),
      { kind: 'motes', plane: 'back', count: 8, drift: 0.4, top: 50, bottom: 160 },
      // wisps of the valley's air rising through the break between the two terraces
      {
        kind: 'smoke',
        plane: 'back',
        emitters: [
          { x: 892, y: 214 },
          { x: 924, y: 206 },
        ],
        tileWidth: 4000,
        drift: 1,
      },
    ],
  },
  causeway: {
    plate: { name: 'back-ridge', parallax: 0.03, offsetY: -22 },
    grade: { multiply: ['causewayWash', 0.24], sun: ['deepOrange', 0.15] },
    layers: [
      { name: 'wisps-ridge', parallax: 0.04, drift: 0.35, fade: true },
      { name: 'causeway-far', parallax: 0.1, offsetY: -50, sinkY: 12, shiftX: -120, fade: true },
      { name: 'causeway-mid', parallax: 0.28, offsetY: -56, sinkY: 10, shiftX: -100, fade: true },
      { name: 'causeway-near', parallax: 0.6, offsetY: -58, shiftX: -40, fade: true },
    ],
    fronts: [{ name: 'causeway-front', parallax: 1.25 }],
    ambient: [
      hawk(200, 70, 40),
      ...wind({ leaves: 8, petals: 6, streaks: 12, speed: 1.4 }),
      // swifts across the sky every fifteen seconds, the camp's fire smoking away to the right
      { kind: 'birds', plane: 'back', period: 900, y: 34 },
      { kind: 'smoke', plane: 'back', emitters: [{ x: 1040, y: 120 }], tileWidth: 4000, drift: 1 },
      // the gust's cue on the zone's own wind beat (the Causeway's `wind` in its mission data)
      {
        kind: 'windCurl',
        plane: 'front',
        period: 540,
        warn: 70,
        gust: 110,
        // the walk line's row along the road, by offset (its `ground` in the mission data)
        road: [
          [-400, 136],
          [64, 144],
          [80, 152],
          [256, 144],
          [272, 136],
          [360, 168],
          [392, 136],
          [560, 120],
          [592, 112],
          [704, 120],
          [720, 128],
          [1040, 120],
          [1056, 112],
        ],
      },
    ],
  },
  edge: {
    plate: { name: 'back-edge', parallax: 0.03, offsetY: -5 },
    grade: {
      multiply: ['edgeWash', 0.3],
      sun: ['redOrange', 0.2],
      phaseTwo: { multiply: ['bloodWash', 0.42], sun: ['crimson', 0.3] },
    },
    layers: [
      { name: 'clouds-far', parallax: 0.06, offsetY: 14, shiftX: -30, drift: 0.12 },
      { name: 'clouds-near', parallax: 0.2, offsetY: 40, shiftX: -30, drift: 0.3 },
    ],
    fronts: [{ name: 'edge-front', parallax: 1.15 }],
    ambient: [
      ...wind({ leaves: 12, petals: 10, streaks: 18, speed: 2.2 }),
      { kind: 'windCurl', plane: 'front', period: 420, warn: 70, gust: 120, road: EDGE_ROAD },
      // dust curling off the lip's tip on the wind
      { kind: 'smoke', plane: 'front', emitters: [{ x: 330, y: 132 }], tileWidth: 4000, drift: 1 },
      { kind: 'mist', plane: 'back', y: 150, height: 26, drift: 0.6, strength: 0.25 },
    ],
  },
};
