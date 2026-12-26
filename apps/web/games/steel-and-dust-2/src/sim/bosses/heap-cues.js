import { activeEnd } from '../../data/moves/define-move.js';
import { vaultOff } from '../brains/enemy/vault.js';
import { beatSpan } from '../hazards/beaten-spans.js';

// the foot of the pole knocks on the stones before he is up on it: what a hero hears first
function plantPole(game, raider) {
  game.io.sfx('polePlant', false, { x: raider.x + raider.facing * 14 });
}

const isBeating = (move, time) =>
  Boolean(move.breaksSpan) && time >= move.startup && time < activeEnd(move);

export const HEAP_CUES = [
  [(move, time) => time === move.plantsAt, plantPole],
  [(move, time) => time === move.vaultAt, vaultOff],
  [isBeating, beatSpan],
];
