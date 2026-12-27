import { plays, sways } from './preah-khan-wall-life.js';

// a hide stretched in its frame: it breathes, and swells and flaps while a gust blows (`wind`: its later half)
const HIDE_BEATS = ['', '', '-1', '-1', '', '-1', '-2', '-3', '-4', '-2', '-3', '-4'];

// The pictures of the Outer Wall's right end, past the painted breach (`pk_wall_painted.py right`)
export const RIGHT_PIECES = {
  // the gate's face with its door inside a door, open to the evening
  'painted-gate': { file: 'wall/painted-gate' },
  'painted-tower': { file: 'wall/painted-tower' },
  // the hall's far wall with its barred window, and the wall the road ends at
  'painted-hall': { file: 'wall/painted-hall' },
  'painted-end': { file: 'wall/painted-end' },
  'painted-tuft': { ...sways('wall/painted-tuft', 11), sink: 1 },
  'hide-windbreak': {
    ...{ file: 'wall/hide-windbreak', sink: 1, wind: true, period: 8 },
    frames: HIDE_BEATS.map((beat) => `wall/hide-windbreak${beat}`),
  },
  // the man behind it, on its skin: at rest, then gathering himself
  'tell-shadow': plays('wall/tell-shadow', [0, 1, 2], 10),
};

// far things of this end alone: name, parallax, `shiftX` and what is their own (`preah-khan-wall-scene.js`). The evening
// behind the small door goes by so slowly that its palm crosses the opening as he walks
export const RIGHT_LAYERS = [['painted-evening', 0.9, 883, { ride: false, offsetY: 150 }]];
