import { FX_SPRITES } from '../../data/fx-sprites.js';
import { drawFxFrame } from './fx-sheets.js';

const SINKS = 1;
const HOT_FRAMES = 2;
const FLICKERS = 3;
// a mark narrower than this has one crack in its middle
const NARROW = 26;
const APART = 17;
const EDGE = 6;
// in step they would look like a pattern
const ASIDE = [0, 3, -2, 2, -3];
const AHEAD = [0, 0.12, 0.05, 0.17, 0.08];

export function crackFrame(share, tick) {
  const last = FX_SPRITES.hunterCrack.frames - 1;
  const frame = Math.max(0, Math.floor(share * (last + 1)));
  const flickers = Math.floor(tick / FLICKERS) % HOT_FRAMES;

  return frame >= last ? last - flickers : frame;
}

// they keep to their places on the road: under a mark that moves the floor cracks anew and nothing slides
function placesIn({ from, to }) {
  if (to - from < NARROW) {
    return [{ x: (from + to) / 2, i: 0 }];
  }

  const first = Math.ceil((from + EDGE) / APART);
  const last = Math.floor((to - EDGE) / APART);

  return Array.from({ length: Math.max(0, last - first + 1) }, (_, at) => {
    const i = first + at;

    return { x: i * APART, i: Math.abs(i) % ASIDE.length };
  });
}

function isCracked({ from, to, share, way }, x) {
  const long = to - from;
  if (!way) {
    return Math.abs(x - (from + to) / 2) <= (long * (0.3 + share)) / 2;
  }

  return (way > 0 ? x - from : to - x) <= long * share + APART;
}

export function drawFloorCracks(painter, sheets, { tick, ...mark }) {
  for (const { x, i } of placesIn(mark)) {
    if (isCracked(mark, x)) {
      drawFxFrame(painter, sheets, {
        ...{ name: 'hunterCrack', frame: crackFrame(mark.share + AHEAD[i], tick + i) },
        ...{ x: x + ASIDE[i], y: mark.floor + SINKS },
      });
    }
  }
}
