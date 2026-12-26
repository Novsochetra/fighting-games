import { activeEnd } from '../../data/moves/define-move.js';
import { shake } from '../fx/camera-fx.js';
import { addDust, dustColor } from '../fx/particles.js';
import { randomBetween } from '../../lib/math.js';
import { nudge } from '../fighters/terrain-motion.js';

const atTick = (field) => (move, time) => move[field] !== undefined && time === move[field];
const charging = (move, time) => Boolean(move.drives) && time < activeEnd(move);
const running = (move, time) => charging(move, time) && time >= move.startup;

// he stamps and hauls the board back over himself: the tell of a charge, felt as well as seen
function stamp(game, fighter) {
  addDust(game, { x: fighter.x + fighter.facing * 6, y: fighter.y, count: 6 });
  shake(game, 1, 5);
  game.io.sfx('boardStamp', false, { x: fighter.x });
}

function creak(game, fighter) {
  game.io.sfx('paddleRaise', false, { x: fighter.x });
}

function plough(game, fighter, { drives }, time) {
  const x = fighter.x + fighter.facing * drives.foot;
  if (time % 2 === 0 && drives.drags.some(([from, until]) => time >= from && time < until)) {
    game.particles.push({
      kind: 'grit',
      x,
      y: fighter.y - 1,
      vx: -fighter.facing * randomBetween(0.4, 2.2),
      vy: -randomBetween(0.8, 2.2),
      life: 26,
      maxLife: 26,
      color: dustColor(game),
    });
  }

  if (drives.steps.includes(time)) {
    addDust(game, { x: x - fighter.facing * 8, y: fighter.y, count: 5 });
  }
}

// a hero the board has caught goes along before it, never through it, and it lets him go after a few
// ticks: `drives` says how far ahead of the bearer he is kept and for how long
function driveAhead(game, fighter, move) {
  const { ahead, ticks } = move.drives;
  for (const target of fighter.hitTargets) {
    const gap = (target.x - fighter.x) * fighter.facing;
    if (target.side && target.state === 'hurt' && gap < ahead) {
      nudge(game.terrain, target, fighter.facing * (ahead - gap));
    }
  }

  fighter.driven = (fighter.driven ?? 0) + 1;
  if (fighter.driven >= ticks) {
    fighter.moveTime = activeEnd(move) - 1;
  }
}

function digIn(game, fighter, { drives }) {
  fighter.vx = -fighter.facing * drives.skid;
  for (const target of fighter.hitTargets) {
    target.vx = fighter.facing * drives.shove;
  }

  addDust(game, { x: fighter.x + fighter.facing * drives.foot, y: fighter.y, count: 6 });
  game.io.sfx('boardKnock', false, { x: fighter.x });
}

// the beats of the Prow Bearer's two blows (moves/prow-moves.js), read with the others in move-cues.js
export const PROW_CUES = [
  [(move, time) => Boolean(move.drives) && time === 0, (_game, fighter) => (fighter.driven = 0)],
  [atTick('stampAt'), stamp],
  [atTick('creakAt'), creak],
  [running, plough],
  [running, (game, fighter, move) => fighter.hitConfirmed && driveAhead(game, fighter, move)],
  [(move, time) => Boolean(move.drives) && time === activeEnd(move), digIn],
];
