import { click, metal, thump } from './layers.js';

// the Gong Bearer's bronze: a short clang off a stopped blow, and three strokes, each deeper in the
// chest, louder and longer than the last
function stroke(live, start, volume) {
  thump(live, { start, from: 130, to: 82, duration: 0.3, volume });
  metal(live, { start, frequencies: [164, 247, 331, 437], duration: 0.7 + volume * 3, volume });
}

export const GONG_SOUNDS = {
  gongRing(live, start) {
    click(live, { start, volume: 0.14, frequency: 2600 });
    metal(live, { start, frequencies: [392, 589, 787], duration: 0.34, volume: 0.1 });
  },

  gongBeat: (live, start) => stroke(live, start, 0.12),

  gongBeatTwo: (live, start) => stroke(live, start, 0.19),

  gongBeatThree: (live, start) => stroke(live, start, 0.28),
};
