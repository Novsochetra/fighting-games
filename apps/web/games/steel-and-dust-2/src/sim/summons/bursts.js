import { FX_SPRITES, fxLength } from '../../data/fx-sprites.js';
import { bodyPoint } from '../fighters/body-point.js';
import { groundAt } from '../stage/terrain.js';

// the step of a sweep's strip that shows it whole
const WHOLE_STEP = 2;

// a one-shot effect strip that only plays and strikes nothing; drawn facing left for direction -1,
// behind the fighters when `behind` is set, and behind the road itself, in the water at its back,
// when `beyond` is. One that `follow`s a fighter stays on the point `at` on its body and loops the
// frames `loop` while the fighter's move has `whileMove`, while it can strike (`whileStriking`),
// for the first `whileDashing` ticks of its dash or while its ultimate shows the strip `whileStrip`,
// then plays out. One with a `flight` flies on along the road, whole, for its `ticks`, then plays out
export function addBurst(game, burst) {
  game.summons.push({ direction: 1, behind: false, ...burst, kind: 'burst', time: 0 });
}

function stillFollows({ fighter, whileMove, whileStriking, whileStrip, whileDashing }) {
  if (whileDashing) {
    return fighter.state === 'dash' && fighter.stateTime < whileDashing;
  }

  if (whileStrip) {
    return fighter.ultFrame?.[0] === whileStrip;
  }

  if (whileStriking) {
    return fighter.hitboxActive;
  }

  return fighter.state === 'attack' && Boolean(fighter.move?.[whileMove]);
}

function followBody(burst) {
  const { fighter, at, loop } = burst.follow;
  const { ticks } = FX_SPRITES[burst.sprite];
  if (!stillFollows(burst.follow)) {
    burst.follow = null;
    burst.time = Math.max(burst.time, (loop[1] + 1) * ticks);
    return;
  }

  Object.assign(burst, bodyPoint(fighter, at), { direction: fighter.facing });
  if (burst.time >= (loop[1] + 1) * ticks) {
    burst.time = loop[0] * ticks;
  }
}

function flyOn(game, burst) {
  const { flight } = burst;
  burst.x += burst.direction * flight.speed;
  burst.y = groundAt(game.terrain, burst.x) - flight.up;

  burst.time = WHOLE_STEP * FX_SPRITES[burst.sprite].ticks;

  flight.ticks--;
  if (flight.ticks === 0) {
    burst.flight = null;
  }
}

export function updateBurst(game, burst) {
  if (burst.flight) {
    flyOn(game, burst);
  }

  if (burst.follow) {
    followBody(burst);
  }

  burst.done = !burst.follow && burst.time >= fxLength(burst.sprite);
}
