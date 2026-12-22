import { wideFar, wideMid, wideWater } from './sambor-prei-kuk-wide-layers.js';

// the ferry leaves in the forest's gold haze and lands under the blue noon of the causeway. Each of the
// day's far layers has its own morning laid over it, the same picture in the morning's colours, and mist
// and low light lie between the nearer ones; all of it gives way with how far the camera has come
const CLEARS = { fadeOut: [20, 600] };
// what lies nearest the water goes first
const LIFTS = { fadeOut: [0, 430] };
// the sky goes from gold to a warm cream, from that to a pale clear blue and last to the day's, each under
// the one before it: gold laid straight over the day's blue is a muddy grey half way. They go in turn, at one
// pace, as the camera swings back when a wave opens and a steep step would flash
const GOLD = { fadeOut: [20, 260] };
const CREAM = { fadeOut: [160, 460] };
const PALE = { fadeOut: [460, 700] };
// and the gold haze in the air is gone by the time that blue comes in
const HAZE = { fadeOut: [20, 340] };

// a plate stands by its scene's own start and a layer by the screen's middle, which is this far apart
const PLATE_START = -8 - 192 * 0.97;
const sky = (name, extra) => ({
  name,
  parallax: 0.03,
  shiftX: PLATE_START,
  once: true,
  ...extra,
});

const onScreen = (name, extra) => ({
  name,
  parallax: 0,
  anchor: 'zone',
  once: true,
  ride: false,
  ...extra,
});

// `sun`: what glitters on the open water, by day and by morning
export const dawnLayers = (sun) => [
  // the engine lays only two plates at a time, so past a change of scene the zone left shows this
  // one's sky behind its last trees: it comes in there before that, and stays behind the far trunk
  sky('back-moat', { order: 0.005 }),
  sky('raft-dawn-pale', { ...PALE, order: 0.007 }),
  sky('raft-dawn-cream', { ...CREAM, order: 0.008 }),
  sky('raft-dawn-sky', { ...GOLD, order: 0.01, fade: true, uncut: true }),
  wideFar('raft-dawn-far', { ...CLEARS, order: 0.121 }),
  wideMid('raft-dawn-mid', { ...CLEARS, once: true, order: 0.251 }),
  wideWater('raft-dawn-water', {
    ...CLEARS,
    ride: false,
    offsetY: 166,
    order: 0.601,
    ripple: { top: 4, amount: 1, period: 110 },
    flow: sun,
  }),
  {
    ...{ name: 'raft-dawn-mist', parallax: 0.5, anchor: 'zone', shiftX: -200, offsetY: 142 },
    ...{ drift: 0.05, order: 0.62, alpha: 0.6, ride: false },
    ...LIFTS,
  },
  // the haze between the ruins and the islets, and between those and the rafts
  onScreen('raft-dawn-haze', { ...HAZE, order: 0.71, alpha: 0.22 }),
  onScreen('raft-dawn-haze', { ...HAZE, order: 0.86, alpha: 0.1 }),
];

// over the rafts, whoever stands on them and the leaves above, but under the trunks nearest the eye
export const DAWN_FRONTS = [
  {
    ...{ name: 'raft-dawn-swell', parallax: 1, anchor: 'zone', once: true, ride: false },
    ...{ shiftX: 78, offsetY: 187, order: 0.9, alpha: 0.5, ...LIFTS },
  },
  onScreen('raft-dawn-haze', { ...CLEARS, order: 1.21, alpha: 0.2, blend: 'multiply' }),
  onScreen('raft-dawn-light', { ...CLEARS, order: 1.22, alpha: 0.15, blend: 'lighter' }),
];
