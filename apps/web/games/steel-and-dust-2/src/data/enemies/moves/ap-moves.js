import { AP_ARRIVAL, AP_KINDLE, AP_STONES } from '../../ap.js';
import { defineMove } from '../../moves/define-move.js';

// `beats` names what the move does, tick by tick (sim/bosses/ap-cues.js). She never blinks red and
// wears no red mark (`calm`, and `ownTells` in her type): her light shows what is coming
const apMove = ({ name, frames, ...spec }) =>
  defineMove({ name, frames, damage: 0, hitbox: null, quiet: true, calm: true, ...spec });

const GONE = [24, 24 + AP_KINDLE.closes];
const IDLE_FRAMES = 12;
const IDLE_TICKS = 12;
const ROUND = 4;

const every = (count, ticks, from = 0) => Array.from({ length: count }, (_, i) => from + i * ticks);

// what stops her has frames of its own to begin with (`starts`), then goes round four of her strip from
// tick `from` till it ends, and the last of the strip show her free again (`freed`)
function held({ starts, from, ticks, freed }) {
  const round = every(Math.ceil((freed[0] - from) / ticks), ticks, from);

  return {
    frameAt: [...starts, ...round, ...freed],
    frameOrder: [
      ...starts.map((_, frame) => frame),
      ...round.map((_, i) => starts.length + (i % ROUND)),
      ...freed.map((_, i) => starts.length + ROUND + i),
    ],
  };
}

export const AP_MOVES = {
  // the court is dark and still; then she comes down out of the trees
  apArrives: apMove({
    name: 'Kindling',
    frames: [AP_ARRIVAL.hidden, AP_ARRIVAL.comes, 8],
    beats: 'arrival',
    armor: true,
    vanish: [0, AP_ARRIVAL.hidden],
    strip: 'idle',
    frameAt: every(IDLE_FRAMES, IDLE_TICKS),
    loopFrames: [0, IDLE_FRAMES - 1, IDLE_TICKS],
  }),
  // it ends when she has climbed out or been caught, long before its ticks run out
  apSwoop: apMove({
    name: 'Swoop',
    frames: [40, 110, 34],
    damage: 13,
    hitbox: [-10, -6, 20, 13],
    knockback: [3.6, -3],
    knockdown: true,
    armor: true,
    beats: 'swoop',
    // drawn back, her hair is already full of wind, and the last of her strip is on the way there
    frameAt: [0, 10, 18, 24, 28, 32, 36, 40, 150, 157, 167],
    frameOrder: [0, 1, 9, 2, 5, 3, 2, 3, 6, 7, 8],
    loopFrames: [3, 5, 4],
  }),
  hairLash: apMove({
    name: 'Hair Lash',
    frames: [34, 12, 46],
    beats: 'lash',
    lashes: [32],
    frameAt: [0, 6, 14, 22, 26, 28, 30, 32, 34, 42, 48, 56, 70],
  }),
  // the second comes as whoever jumped the first is back on their feet
  hairLashTwice: apMove({
    name: 'Hair Lash',
    frames: [34, 58, 46],
    beats: 'lash',
    lashes: [32, 78],
    strip: 'hairLash',
    // her hair swings back the way it came before it strikes again
    frameAt: [
      0, 6, 14, 22, 26, 28, 30, 32, 34, 42, 48, 53, 57, 61, 72, 74, 76, 78, 80, 88, 94, 104, 120,
    ],
    frameOrder: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 5, 4, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12],
  }),
  apWisps: apMove({
    name: 'Wisps',
    frames: [30, 10, 40],
    beats: 'wisps',
    // her lips part a moment before the first of them
    frameAt: [0, 8, 18, 27, 38, 48, 58, 68],
  }),
  lightsOut: apMove({
    name: 'Lights Out',
    frames: [GONE[0], AP_KINDLE.closes, 60],
    beats: 'kindle',
    vanish: GONE,
    // the last of her strip is the lines that are left of her as she goes: out of sight she is done with them, or
    // her light would flare on them
    frameAt: [0, 8, 12, 15, 19, GONE[0], 75, 83, 110],
    frameOrder: [0, 1, 2, 3, 8, 4, 5, 6, 7],
  }),
  stoneFall: apMove({
    name: 'Stone Fall',
    frames: [45, AP_STONES.every * AP_STONES.count, 40],
    beats: 'stones',
    // one wave runs down her hair in three frames, so it trembles as she holds it up
    frameAt: [0, 10, 25, 35, 45, 111, 130],
    loopFrames: [2, 4, 8],
  }),
  // if nobody finds her among the lights she kindles behind her prey once more
  falseLights: apMove({
    name: 'False Lights',
    frames: [70, 340, 24],
    beats: 'falseLights',
    armor: true,
    bossUltimate: true,
    continues: true,
    vanish: [70, 410],
    then: 'lightsOut',
    // she comes back by the steps she went
    frameAt: [0, 16, 30, 46, 61, 412, 414, 418, 426],
    frameOrder: [0, 1, 2, 3, 4, 3, 5, 6, 7],
  }),
  // her ribbon of light torn short on the thorns, she hangs there with her eyes shut
  apCaught: apMove({
    name: 'Caught',
    frames: [0, 180, 20],
    beats: 'caught',
    exposed: true,
    ...held({ starts: [0, 6], from: 13, ticks: 8, freed: [180, 190] }),
  }),
  apFound: apMove({
    name: 'Found',
    frames: [0, 150, 20],
    beats: 'found',
    exposed: true,
    ...held({ starts: [0, 7], from: 17, ticks: 9, freed: [150] }),
  }),
  // the one time she falls below half: it strikes nobody, and shows that she is another from now on
  apTurns: apMove({
    name: 'Mistrise',
    frames: [16, 20, 26],
    beats: 'turns',
    armor: true,
    strip: 'lightsOut',
    frameAt: [0, 6, 16, 36, 44, 53],
    frameOrder: [0, 1, 4, 5, 6, 7],
  }),
};
