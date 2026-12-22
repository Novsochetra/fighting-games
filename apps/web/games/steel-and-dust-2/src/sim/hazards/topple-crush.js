import { TOPPLE, TOPPLE_HIT, stuffOf, toppleSpan } from '../../data/topples.js';
import { pinUnder } from '../bosses/pinned.js';
import { isStone } from '../bosses/stone.js';
import { applyHit } from '../combat/apply-hit.js';
import { hurtBox, overlaps } from '../combat/boxes.js';
import { punch, shake } from '../fx/camera-fx.js';
import { buzz } from '../fx/haptics.js';
import { breakOver, burstLanding } from '../fx/topple-fx.js';
import { strikeCoversIn } from './covers.js';
import { hazardAttacker } from './hazard-attacker.js';

// the world catches its breath for a moment as it lands on somebody
const CRUSH_HOLD = 12;
// the damage a boss takes is shown over his head, clear of the bricks
const OVER_HEAD = 56;

function toppleArea(topple) {
  const { from, to } = toppleSpan(topple);

  return {
    x: from,
    y: topple.y - TOPPLE.over,
    width: to - from,
    height: TOPPLE.over + TOPPLE.under,
  };
}

function hitFor(target) {
  if (target.side === 'player') {
    return TOPPLE_HIT.hero;
  }

  return target.def?.boss ? TOPPLE_HIT.boss : TOPPLE_HIT.raider;
}

// a raider caught is the hero's hit, so it scores and builds the combo; a hero caught is hurt as
// by a raider's
function crush(game, topple, target) {
  const hero = target.side === 'player';
  const side = hero ? 'enemy' : 'player';
  const attacker = hazardAttacker(
    { x: topple.x, direction: topple.direction, side },
    hero ? 'none' : 'axe',
  );
  const move = hitFor(target);

  const boss = Boolean(target.def?.boss);
  const numberY = boss ? target.y - OVER_HEAD : undefined;
  const hit = { attacker, target, move, x: target.x, y: target.y - 16, numberY };
  const struck = applyHit(game, hit);
  if (struck && boss && !isStone(target)) {
    pinUnder(game, target);
    showCrushed(game, topple, target);
  }

  return struck;
}

// he is held still for so long that the armor's gold, or the white of a hit, would stay a flat
// shape over him all through it: he flashes and is seen again (render/fighters/crushed-look.js)
function showCrushed(game, topple, target) {
  Object.assign(target, { flashTime: 0, armorFlash: 0, crushedAt: game.tickCount });
  breakOver(game, topple, target);
}

function crushAll(game, topple) {
  const area = toppleArea(topple);
  strikeCoversIn(game, area);

  return game.fighters.slice().filter((target) => {
    const body = hurtBox(target);

    return body && !target.entering && overlaps(area, body) && crush(game, topple, target);
  });
}

// the deck is pushed onto the run's own list, never put in a new one: the tiled ground's picture is
// kept by that list, and a new one would lay every tile in view again on this very tick
export function landTopple(game, topple, deck) {
  const crushed = crushAll(game, topple);
  if (topple.deck) {
    game.terrain.platforms.push(deck);
  }

  topple.landedAt = game.tickCount;
  if (crushed.length) {
    game.slowMotion = Math.max(game.slowMotion, CRUSH_HOLD);
  }

  burstLanding(game, topple);
  shake(game, 6, 26);

  const { from, to } = toppleSpan(topple);
  const middle = (from + to) / 2;
  punch(game, { x: middle - game.camera.x, y: topple.y, time: 12, kickX: 0, kickY: 4 });
  buzz(game, 'bossKnockOut');
  for (const sound of stuffOf(topple).land) {
    game.io.sfx(sound, false, { x: middle });
  }
}
