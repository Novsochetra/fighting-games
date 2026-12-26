import { HEAP_FX } from '../../art/heap-colors.js';
import { FALLING_PLANKS } from '../../data/lake-hazards.js';
import { SPAN_BREAKING } from '../../data/span-breaking.js';
import { activeEnd } from '../../data/moves/define-move.js';
import { clamp } from '../../lib/math.js';
import { endMove } from '../fighters/actions.js';
import { fxBetween } from '../fx/fx-random.js';
import { addDust } from '../fx/particles.js';
import { startShaking } from './falling-planks.js';

const SPLINTERS = 6;

export function postAt(plank, { x }) {
  const side = x < plank.x ? -1 : 1;

  return {
    plank,
    x: plank.x + side * (FALLING_PLANKS.width / 2 + SPAN_BREAKING.back),
    facing: -side,
  };
}

const canBeat = (breaker, span) =>
  span?.state === 'whole' && Math.abs(breaker.x - postAt(span, breaker).x) <= SPAN_BREAKING.slack;

const beats = (plank) => (fighter) =>
  fighter.state === 'attack' && Boolean(fighter.move?.breaksSpan) && fighter.ai.span === plank;

// who is beating at a span, how far through it he is (0 to 1), and where his timber lands; null while
// nobody is, for a span left half broken is begun again from the top
export function splitOf(game, plank) {
  const breaker = game.fighters?.find(beats(plank));
  if (!breaker) {
    return null;
  }

  const { move, moveTime, x, facing } = breaker;

  return {
    share: clamp((moveTime - move.startup) / move.active, 0, 1),
    x: x + facing * SPAN_BREAKING.ahead,
    facing,
  };
}

function throwSplinters(game, { x, y }) {
  for (let i = 0; i < SPLINTERS; i++) {
    game.particles.push({
      kind: 'grit',
      x: x + fxBetween(game, -4, 4),
      y: y - fxBetween(game, 0, 2),
      vx: fxBetween(game, -1.3, 1.3),
      vy: fxBetween(game, -2, -0.6),
      life: 44,
      maxLife: 44,
      color: HEAP_FX.splinter,
    });
  }

  addDust(game, { x, y, count: 2 });
}

// one shoved off his post has to go back to it and start over
export function beatSpan(game, breaker, move, time) {
  const { span } = breaker.ai;
  if (!canBeat(breaker, span)) {
    endMove(game, breaker);
    return;
  }

  if ((time - move.startup) % move.stroke === move.landsAt) {
    const x = breaker.x + breaker.facing * SPAN_BREAKING.ahead;
    game.io.sfx('blunt', false, { x });
    throwSplinters(game, { x, y: span.y });
  }

  if (time === activeEnd(move) - 1) {
    startShaking(game, span);
  }
}
