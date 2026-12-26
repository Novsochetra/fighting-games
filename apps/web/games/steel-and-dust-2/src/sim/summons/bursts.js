import { FX_SPRITES, fxLength } from '../../data/fx-sprites.js';
import { bodyPoint } from '../fighters/body-point.js';

// a one-shot effect strip that only plays and strikes nothing; drawn facing left for direction -1,
// behind the fighters when `behind` is set, and behind the road itself, in the water at its back,
// when `beyond` is. One that `follow`s a fighter stays on the point `at` on its body and loops the
// frames `loop` while the fighter's move has `whileMove`, while it can strike (`whileStriking`),
// for the first `whileDashing` ticks of its dash or while its ultimate shows the strip `whileStrip`,
// then plays out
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

export function updateBurst(_game, burst) {
  if (burst.follow) {
    followBody(burst);
  }

  burst.done = !burst.follow && burst.time >= fxLength(burst.sprite);
}
