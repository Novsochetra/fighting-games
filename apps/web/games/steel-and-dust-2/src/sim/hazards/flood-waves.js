import { applyHit } from '../combat/apply-hit.js';
import { hurtBox, overlaps } from '../combat/boxes.js';
import { isSheltered, stoneInWay } from '../combat/shelter.js';
import { bodyPoint } from '../fighters/body-point.js';
import { shake } from '../fx/camera-fx.js';
import { floodSplash } from '../fx/flood-fx.js';
import { floorBelow, groundAt } from '../stage/terrain.js';
import { hazardAttacker } from './hazard-attacker.js';
import { TIDE_BREAK, TIDE_RANGE, leavesCauseway } from './tides.js';

// the club's head where it lands and the small of his back, in his own units
const CLUB = { ahead: 48 };
const BACK = { ahead: -20 };
const WAVE_DAMAGE = 12;
const RING_DAMAGE = 12;
const CLUB_REACH = { ahead: 8, width: 50, height: 32 };
const CLUB_HIT = { knockback: [3, -4], knockdown: true, hitstop: 9, hitstun: 26 };

// a stone on the causeway stops the club, and what the blow sends out starts on this side of it
const SHORT_OF_STONE = 14;

function reachedAt(game, boss, { ahead }) {
  const { x } = bodyPoint(boss, { ahead });
  const facing = Math.sign(x - boss.x);
  const from = { x: boss.x, y: boss.y, facing };
  const stone = stoneInWay(game.terrain, from, Math.abs(x - boss.x));

  let at = stone ? stone.x - facing * SHORT_OF_STONE : x;
  while (leavesCauseway(game.terrain, boss.y, at) && (at - boss.x) * facing > 0) {
    at -= facing * 4;
  }

  return at;
}

function sendWave(game, boss, { x, direction }) {
  game.projectiles.push({
    kind: 'tide',
    look: 'flood',
    size: 2,
    x,
    y: groundAt(game.terrain, x),
    direction,
    speed: 0,
    side: boss.side,
    time: 0,
    breakAt: TIDE_RANGE - TIDE_BREAK,
    damage: WAVE_DAMAGE,
    hitTargets: new Set(),
  });
  game.io.sfx('tide', false, { x, dir: direction });
}

function sendRing(game, boss, x) {
  for (const direction of [-1, 1]) {
    game.shockwaves.push({
      x: x + direction * 6,
      y: floorBelow(game.terrain, x, boss.y),
      level: boss.y,
      direction,
      side: boss.side,
      time: 0,
      hitTargets: new Set(),
      damage: RING_DAMAGE,
      style: boss.def.fxStyle,
    });
  }
}

// a blow inside a longer move strikes only on the tick it lands
function strikeUnder(game, boss, damage) {
  const { ahead, width, height } = CLUB_REACH;
  const near = bodyPoint(boss, { ahead }).x;
  const far = bodyPoint(boss, { ahead: ahead + width }).x;
  const area = { x: Math.min(near, far), y: boss.y - height, width: width * boss.scale, height };

  for (const target of game.fighters.filter(({ side }) => side !== boss.side)) {
    const body = hurtBox(target);
    if (body && overlaps(area, body) && !isSheltered(game.terrain, boss, target)) {
      const attacker = hazardAttacker(
        { x: boss.x, direction: boss.facing, side: boss.side },
        'hammer',
      );
      applyHit(game, {
        attacker,
        target,
        move: { damage, ...CLUB_HIT },
        x: target.x,
        y: target.y - 16,
      });
    }
  }
}

const SENDS = {
  ring: sendRing,
  wave: (game, boss, x) => sendWave(game, boss, { x, direction: boss.facing }),

  waves(game, boss, x) {
    sendWave(game, boss, { x, direction: boss.facing });
    sendWave(game, boss, { x: reachedAt(game, boss, BACK), direction: -boss.facing });
  },
};

export function landClub(game, boss, { clubLands }) {
  const x = reachedAt(game, boss, CLUB);
  floodSplash(game, { x, y: groundAt(game.terrain, x) }, { behind: false });
  shake(game, 6, 18);
  game.io.sfx('boom', false, { x });

  if (clubLands.strikes) {
    strikeUnder(game, boss, clubLands.strikes);
  }

  SENDS[clubLands.sends](game, boss, x);
}
