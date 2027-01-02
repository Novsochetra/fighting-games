import { OPEN } from '../../../data/enemies/pressure-king-beats.js';
import { KING_AT, kingSpots } from '../../../data/enemies/pressure-king-spots.js';
import { bodyPoint } from '../../fighters/body-point.js';
import { shake } from '../../fx/camera-fx.js';
import { passes } from '../duel-acts.js';
import { bits, hotSparks, puff } from './dust.js';

const STUCK = ['drill', 2];
// the steam goes off over his window, or it would hide him in it
const OVER_WINDOW = 34;
const TUGS = { from: 26, every: 22, lasts: 5 };
const REELS = 12;

const windowOf = (boss, pose) => {
  const [ahead, up] = kingSpots(pose).window;

  return bodyPoint(boss, { ahead, up });
};

// fast on his drill he pulls at it, and the planks give a little each time
function tug(game, boss, { age }) {
  const since = (age - TUGS.from) % TUGS.every;
  if (age < TUGS.from || since >= TUGS.lasts) {
    return;
  }

  boss.duel.aside = -boss.facing * (since < TUGS.lasts / 2 ? 2 : 1);
  if (since < 1) {
    const x = boss.x + boss.facing * KING_AT.drillStuck[0];
    bits(game, { x, y: boss.y, count: 3, spread: 8, up: 2.2 });
    game.io.sfx('kingTugs', false, { x });
  }
}

// his window stands open, and all that holds him up is the drill in the floor
export function playOpen(game, boss, act) {
  const { duel } = boss;
  const { opens, shuts } = act.beats ?? OPEN;
  duel.pose = STUCK;
  duel.isOpen = act.age >= opens && act.age < shuts;
  tug(game, boss, act);
  const at = windowOf(boss, STUCK);
  if (passes(act, opens)) {
    puff(game, { x: at.x, y: at.y - OVER_WINDOW });
    game.io.sfx('kingOpens', false, { x: boss.x });
  }

  if (passes(act, shuts)) {
    game.io.sfx('kingShuts', false, { x: boss.x });
  }
}

// his own bomb comes home: he goes over backward on one foot, and catches himself on the drill
export function playStruck(game, boss, act) {
  const { duel } = boss;
  duel.pose = ['hurt', 0];
  duel.isOpen = true;
  duel.aside = -boss.facing * Math.min(6, act.age);
  if (passes(act, REELS)) {
    const at = windowOf(boss, duel.pose);
    hotSparks(game, { ...at, count: 8 });
    shake(game, 3, 10);
  }
}
