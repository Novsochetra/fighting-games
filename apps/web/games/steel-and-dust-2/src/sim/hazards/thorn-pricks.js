import { FENCE } from '../../data/lake-hazards.js';
import { THORNS, THORN_PRICK } from '../../data/thorn-fences.js';
import { applyHit } from '../combat/apply-hit.js';
import { isBroken } from './fences.js';
import { hazardAttacker } from './hazard-attacker.js';
import { propArt } from './prop-art.js';
import { throwCanes } from './thorn-canes.js';

const THROWN = new Set(['hurt', 'juggle']);

// the side of the canes a body is held to, even as it flies at them
const sideOf = (fence, fighter) =>
  fence.sides.get(fighter) ?? (Math.sign(fighter.x - fence.x) || 1);

function fliesInto(fence, fighter) {
  const side = sideOf(fence, fighter);
  const isNear = side * (fighter.x - fence.x) <= FENCE.halfWidth + THORNS.near;
  const isLow = fighter.y > fence.y - THORNS.height && fighter.y <= fence.y + 1;

  return isNear && isLow && fighter.vx * side < -THORNS.speed;
}

// a raider pricked is the hero's hit, so it scores and builds the combo as a trap's does; a hero
// pricked is hurt as by a raider's
function prick(game, fence, target) {
  const side = sideOf(fence, target);
  const attacker = hazardAttacker(
    { x: fence.x, direction: side, side: target.side === 'player' ? 'enemy' : 'player' },
    'knife',
  );
  const y = target.y - 16;
  if (!applyHit(game, { attacker, target, move: THORN_PRICK, x: fence.x, y })) {
    return;
  }

  target.ai.pricked = true;
  fence.shake = FENCE.shake;
  throwCanes(game, { x: fence.x, y: target.y, count: THORNS.canes, height: 30 });
  game.io.sfx('thornPrick', false, { x: fence.x });
}

// before the fences hold everyone back (fences.js), which stills whoever flies into one
export function updateThornPricks(game) {
  const isThorny = Boolean(propArt(game, 'fence').thorns);
  const thorns = game.fences.filter((fence) => (isThorny || fence.hurdle) && !isBroken(fence));
  if (!thorns.length) {
    return;
  }

  for (const fighter of game.fighters.slice()) {
    if (!THROWN.has(fighter.state)) {
      fighter.ai.pricked = false;
    } else if (!fighter.ai.pricked && !fighter.def.boss) {
      const fence = thorns.find((one) => fliesInto(one, fighter));
      if (fence) {
        prick(game, fence, fighter);
      }
    }
  }
}
