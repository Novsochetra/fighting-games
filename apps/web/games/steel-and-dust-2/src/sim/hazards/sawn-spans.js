import { FX_COLORS } from '../../art/fx-colors.js';
import { FALLING_PLANKS } from '../../data/lake-hazards.js';
import { SAWING } from '../../data/sawing.js';
import { activeEnd } from '../../data/moves/define-move.js';
import { clamp } from '../../lib/math.js';
import { endMove } from '../fighters/actions.js';
import { fxBetween } from '../fx/fx-random.js';
import { startShaking } from './falling-planks.js';

const DUST = 5;
// pushed further from his post than this, his blade no longer meets the boards
const SLACK = SAWING.bite - SAWING.kneel;

// where a Sawyer kneels: on the bank just past the span's end nearer him
export function postAt(plank, { x }) {
  const side = x < plank.x ? -1 : 1;

  return {
    plank,
    x: plank.x + side * (FALLING_PLANKS.width / 2 + SAWING.kneel),
    facing: -side,
  };
}

const canSaw = (sawyer, span) =>
  span?.state === 'whole' && Math.abs(sawyer.x - postAt(span, sawyer).x) <= SLACK;

const sawsAt = (plank) => (fighter) =>
  fighter.state === 'attack' && Boolean(fighter.move?.saws) && fighter.ai.span === plank;

// who is sawing at a span, how far through it he is (0 to 1), and where his blade bites; null while
// nobody is, for a span left half sawn is begun again from the top
export function cutOf(game, plank) {
  const sawyer = game.fighters?.find(sawsAt(plank));
  if (!sawyer) {
    return null;
  }

  const { move, moveTime, x, facing } = sawyer;

  return {
    share: clamp((moveTime - move.startup) / move.active, 0, 1),
    x: x + facing * SAWING.bite,
    facing,
  };
}

function throwSawdust(game, { x, y, facing }) {
  for (let i = 0; i < DUST; i++) {
    game.particles.push({
      kind: 'grit',
      x: x + fxBetween(game, -1, 1),
      y: y + fxBetween(game, 0, 3),
      vx: -facing * fxBetween(game, 0.1, 1.1),
      vy: fxBetween(game, -1.1, 0.2),
      life: 44,
      maxLife: 44,
      color: FX_COLORS.sawdust,
    });
  }
}

// a rasp and a spray of dust each stroke, and as he is through the span shakes and drops, as if a hero
// had stood on it. One that is going already leaves him nothing to saw, and one shoved off his post
// goes back to it and starts over
export function saw(game, sawyer, move, time) {
  const { span } = sawyer.ai;
  if (!canSaw(sawyer, span)) {
    endMove(game, sawyer);
    return;
  }

  const bite = { x: sawyer.x + sawyer.facing * SAWING.bite, y: span.y, facing: sawyer.facing };
  if ((time - move.startup) % move.stroke === 0) {
    game.io.sfx('sawRasp', false, { x: bite.x });
    throwSawdust(game, bite);
  }

  if (time === activeEnd(move) - 1) {
    startShaking(game, span);
  }
}
