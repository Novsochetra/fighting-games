import { FX_SPRITES, fxLength } from '../../data/fx-sprites.js';
import { bodyPoint } from '../fighters/body-point.js';
import { currentZone } from '../stage/mission.js';

// a one-shot effect strip that only plays and strikes nothing; drawn facing left for direction -1,
// behind the fighters when `behind` is set, and behind the road itself, in the water at its back,
// when `beyond` is. One that `follow`s a fighter stays on the point `at` on its body and loops the
// frames `loop` while the fighter's move has `whileMove`, while it can strike (`whileStriking`) or
// while its ultimate shows the strip `whileStrip`, then plays out. One with a `hold` stays on its first
// frame for that many ticks before it does, and one that has a `drift` goes so far aside in a tick
export function addBurst(game, burst) {
  game.summons.push({ direction: 1, behind: false, ...burst, kind: 'burst', time: 0 });
}

// the same burst in the colours of the zone it goes off in, where the zone names one (its `burstLooks`)
export function addZoneBurst(game, burst) {
  const look = game.stage && currentZone(game)?.burstLooks?.[burst.sprite];
  addBurst(game, { ...burst, ...(look && { look }) });
}

function stillFollows({ fighter, whileMove, whileStriking, whileStrip }) {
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
  if (burst.drift) {
    burst.x += burst.drift;
  }

  if (burst.follow) {
    followBody(burst);
  }

  if (burst.hold > 0) {
    burst.hold--;
    burst.time = 1;
  }

  burst.done = !burst.follow && burst.time >= fxLength(burst.sprite);
}
