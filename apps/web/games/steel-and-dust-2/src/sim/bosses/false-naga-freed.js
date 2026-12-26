import { COLORS } from '../../art/colors.js';
import { shake } from '../fx/camera-fx.js';
import { showBanner } from '../fx/effects.js';
import { SLAB_COUNT, setSlab } from '../hazards/false-naga-slab-back.js';
import { addBurst } from '../summons/bursts.js';
import { raiseChest } from './false-naga-chest.js';
import { isInOpenPool, waterAtIt, watersOf } from './false-naga-places.js';
import { swellUp } from './false-naga-swell.js';
import { poolOf, sinkTo } from './false-naga-swim.js';
import { shareOf, smooth } from './false-naga-timeline.js';
import { boilAt, greatSplash, gushAt, plopAt, ringAt } from './false-naga-water.js';

// it goes down as it lies and is dragged back off the stones, its head last (false-naga-end-frames.js);
// `boils` and `columns` are [tick, how far aside of it]
const SLIDES = {
  depth: [
    [0, 0],
    [8, 0],
    [34, 26],
    [50, 38],
    [64, 56],
    [72, 110],
  ],
  back: { from: 8, until: 40, pace: 0.5 },
  swells: { up: [4, 26], down: [60, 78], high: 0.42 },
  boils: [
    [6, -34],
    [14, 34],
    [24, -28],
    [34, 30],
    [46, -34],
    [58, 32],
  ],
  columns: [
    [42, 42],
    [57, -50],
    [68, 0],
  ],
  closes: 65,
  // what air was in it comes up after it
  bubbles: [84, 92, 99],
  lasts: 108,
};
const OFF_BANK = 14;
// the water it held back: heard first, then it brings the slabs up one after the other, and the chest
const FREES = { slabs: 14, every: 30, chest: 62, lasts: 116 };

export const holdsWaterBack = (boss) =>
  Boolean(boss?.def?.inPools) && !['falseNagaFrees', 'rest'].includes(boss.yielding?.phase);

export function goTo(boss, phase) {
  Object.assign(boss.yielding, { phase, time: 0 });
}

function swellRound(game, boss, time) {
  const { up, down, high } = SLIDES.swells;
  const grown = smooth(shareOf({ from: up[0], until: up[1] }, time));
  const fallen = smooth(shareOf({ from: down[0], until: down[1] }, time));
  if (time >= up[0] && fallen < 1) {
    swellUp(game, boss, { x: boss.x, high: high * grown * (1 - fallen) });
  }
}

// the open pool is narrow, and none of its water stands up on the bank
const columnAt = (game, x, aside) =>
  isInOpenPool(game, x) ? Math.min(x + aside, watersOf(game)[2].right - OFF_BANK) : x + aside;

const asideOf = (marks, time) => marks.find(([at]) => at === time)?.[1];

function stirRound(game, boss, time) {
  const boils = asideOf(SLIDES.boils, time);
  if (boils !== undefined) {
    boilAt(game, boss.x + boils);
  }

  const column = asideOf(SLIDES.columns, time);
  if (column !== undefined) {
    const x = Math.round(columnAt(game, boss.x, column));
    const at = { x, y: Math.round(waterAtIt(game, boss.x)) + 2 };
    addBurst(game, { sprite: 'falseNagaColumn', ...at, scale: 1, behind: 'paving' });
    game.io.sfx('splash', false, { x: at.x, vol: 0.7 });
  }

  if (time === SLIDES.closes) {
    greatSplash(game, boss.x);
    gushAt(game, boss.x);
    shake(game, 5, 20);
  }

  if (SLIDES.bubbles.includes(time)) {
    boilAt(game, boss.x);
  }
}

function falseNagaSlides(game, boss, { time }) {
  if (time === 1) {
    game.io.sfx('falseNagaSlides', false, { x: boss.x });
  }

  const { from, until, pace } = SLIDES.back;
  if (time >= from && time < until) {
    boss.x -= boss.facing * pace;
  }

  sinkTo(game, boss, SLIDES, time);
  swellRound(game, boss, time);
  stirRound(game, boss, time);

  if (time >= SLIDES.lasts) {
    goTo(boss, 'falseNagaFrees');
  }
}

function wellUp(game) {
  for (const { left, right } of watersOf(game)) {
    const x = (left + right) / 2;
    plopAt(game, x);
    ringAt(game, x);
  }
}

function tellOfEnd(game, { x, def }) {
  const { banner: text, sub, time, place } = def.yields;
  showBanner(game, { text, sub, time, place, color: COLORS.gold });
  game.io.sfx('falseNagaFrees', false, { x });
}

function falseNagaFrees(game, boss, { time }) {
  if (time === 1) {
    tellOfEnd(game, boss);
  }

  if (time % FREES.every === 1) {
    wellUp(game);
  }

  const since = time - FREES.slabs;
  if (since >= 0 && since % FREES.every === 0 && since < FREES.every * SLAB_COUNT) {
    setSlab(game, boss, since / FREES.every);
  }

  if (time === FREES.chest) {
    raiseChest(game, boss);
  }

  if (time >= FREES.lasts) {
    poolOf(boss).swim = null;
    goTo(boss, 'rest');
  }
}

export const FALSE_NAGA_FREES = { falseNagaSlides, falseNagaFrees };
