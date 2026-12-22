import { hookBlock } from '../hazards/block-hook.js';
import { throwBrick } from '../hazards/bricks.js';
import { throwFig } from '../hazards/fig-fruit.js';

// the beats of Sambor Prei Kuk's raiders, read with its lions' in sambor-cues.js
export const SAMBOR_RAIDER_CUES = [
  [(move, time) => Boolean(move.bricks?.includes(time)), throwBrick],
  [(move, time) => Boolean(move.figs?.includes(time)), throwFig],
  [(move, time) => Boolean(move.tug) && time === move.startup, hookBlock],
];
