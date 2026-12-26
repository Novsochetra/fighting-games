import { crackStrip, WEAR } from '../board-wear.js';

// the Prow Bearer carries the striped bow board of a wrecked boat before him and swings a paddle.
// Light blows from the front stop on the board while he stands, walks or charges behind it. Late in
// his swing he sets it aside, and it ends at his head (`shieldTop`), so a blow from behind, from
// over it or into the swing gets through. `loose` is the board on its own
const BOARD_STRIPS =
  'idle 4, walk 8, attack 9/5, hurt 4, worn-hop 3, worn-rush 10, getup 7, block 3, loose 10';
// strips with no cracks laid over them: `dead` is him as he falls, empty-handed (sim/fx/kept-gear.js),
// `hop` and `rush` carry a whole board, `reel` one that has just given way; `oar` and `half*` are the
// paddle and the board's halves on their own
const PLAIN_STRIPS = 'turn 1, reel 2, dead 7, hop 3, rush 10, oar 9, halfHigh 7, halfLow 9';
// he fights on without the board, the paddle in both hands
const BARE_STRIPS = 'idle 4, walk 5, attack 9/5, hurt 4, hop 3, getup 5';

const rowsOf = (strips, nameOf) =>
  strips.split(', ').map((entry) => {
    const [strip, count] = entry.split(' ');

    return `${nameOf(strip)} ${count}`;
  });

export const bareStrip = (strip) => `bare-${strip}`;

// his sheet: his rows, and then what cracks his board shows, row for row, at each stage of its wear
export const PROW_SHEET_STRIPS = [
  BOARD_STRIPS,
  PLAIN_STRIPS,
  ...rowsOf(BARE_STRIPS, bareStrip),
  ...WEAR.flatMap(({ stage }) => rowsOf(BOARD_STRIPS, (strip) => crackStrip(stage, strip))),
].join(', ');

const PROW = {
  name: 'Prow Bearer',
  sprite: 'prow',
  hp: 70,
  speed: 0.55,
  range: 28,
  palette: 'brute',
  weapon: 'shield',
  voicePitch: 0.8,
  attackMove: 'prowSwing',
  turns: { ticks: 24, past: 6 },
  getupTicks: 27,
  airStrip: 'hop',
  landsFor: 9,
  scale: 1.12,
  guardPose: { frontArm: 0.6, frontForearm: -0.9, weaponAngle: -1.57 },
};

export const PROW_RAIDERS = {
  prow: {
    ...PROW,
    shield: true,
    shieldTop: 16,
    pushesOff: -4.6,
    hint: 'prow',
    lunge: true,
    lungeMove: 'prowRush',
    lungeRange: [40, 110],
    lungeChance: 0.04,
    fromAhead: true,
    woodBoard: true,
    // the board's middle, ahead of his feet
    boardAhead: 13,
    drops: ['loose', 'oar'],
    // what he is once the board has broken in his hands: no guard, no charge
    bereft: { ...PROW, look: 'bare', drops: ['oar'] },
  },
};
