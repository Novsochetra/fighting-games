import { MISSILE } from '../data/rules.js';
import { lengthOf } from '../lib/vectors.js';
import { offsetBetween } from '../lib/wrapped.js';
import { dropShield, hurt, seatOf } from './combat.js';
import { spotOf } from './jet.js';
import { createMissile, fateOf, groundAhead, guideMissile, loseTarget } from './missiles.js';
import { isLocked, isOwned } from './seat.js';

const IDS_EACH = 4096;

const nextId = (match, seat) => {
  match.launches += 1;

  return seat.id * IDS_EACH + (match.launches % IDS_EACH);
};

export function launch(match, seat) {
  const rail = seat.rails.findIndex((wait) => wait <= 0);
  if (rail < 0 || !seat.alive) {
    return false;
  }

  seat.rails[rail] = seat.aircraft.fight.reload;
  dropShield(seat);
  const target = isLocked(seat) ? seat.lock.target : null;
  const mark = target === null ? groundAhead(seat.jet, match.terrain) : null;
  const missile = createMissile(seat, { id: nextId(match, seat), rail, target, mark });
  match.missiles.push(missile);
  match.emit('launch', { seat, missile });
  match.link?.launch(missile);

  return true;
}

export function shakeOff(match, seat) {
  for (const missile of match.missiles) {
    const near = lengthOf(offsetBetween(missile.spot, spotOf(seat.jet))) < MISSILE.dodge;
    if (missile.target === seat.id && near) {
      loseTarget(missile);
      match.emit('dodged', { seat, missile });
      match.link?.dodge(missile);
    }
  }
}

function strike(match, missile, fate) {
  const prey = missile.target === null ? null : seatOf(match, missile.target);
  const [x, , deep] = missile.spot;
  const water = match.terrain.isWater(x, deep) && match.terrain.height(x, deep) < 1;
  match.emit('strike', { missile, inAir: fate !== 'ground', water, prey });

  if (fate === 'target' && prey && isOwned(prey)) {
    hurt(match, prey, { by: missile.from, damage: MISSILE.damage, weapon: 'missile' });
  }
}

export function flyMissiles(match, seconds) {
  const flying = [];

  for (const missile of match.missiles) {
    const prey = missile.target === null ? null : seatOf(match, missile.target);
    if (prey && !prey.alive) {
      loseTarget(missile);
    }

    guideMissile(missile, missile.target === null ? null : prey, seconds);
    const fate = fateOf(missile, match.terrain, seconds);
    if (fate === null) {
      flying.push(missile);
    } else {
      strike(match, missile, fate);
    }
  }

  match.missiles = flying;
}

export const missilesAt = (match, seat) =>
  match.missiles.filter(({ target }) => target === seat.id);
