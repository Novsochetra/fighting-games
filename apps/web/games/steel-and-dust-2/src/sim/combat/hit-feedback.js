import { COLORS } from '../../art/colors.js';
import { randomBetween } from '../../lib/math.js';
import { sparkColorOf } from '../fighters/hero-colors.js';
import { isPlayer, weaponOf } from '../fighters/loadout.js';
import { punch, shake } from '../fx/camera-fx.js';
import { addImpact, addRing, addSpeedLines } from '../fx/effects.js';
import { buzz } from '../fx/haptics.js';
import { heavyImpact } from '../fx/heavy-feel.js';
import { addSparks } from '../fx/particles.js';
import { besideBody } from './beside-body.js';
import { addToRow, isGathered } from './blow-row.js';
import { ringsOut } from './exposed.js';
import { washOf } from './hurt-wash.js';

function shakeAmount(hitstop) {
  if (hitstop >= 9) {
    return 3;
  }

  return hitstop >= 7 ? 2 : 1;
}

function damageNumberColor(attacker, damage) {
  if (!isPlayer(attacker)) {
    return COLORS.scarlet;
  }

  if (damage >= 14) {
    return COLORS.tangerine;
  }

  return damage >= 9 ? COLORS.butter : COLORS.white;
}

export function attackerWeapon(game, attacker) {
  return isPlayer(attacker) ? weaponOf(game, attacker) : null;
}

export function showImpact(game, hit, { direction, hitstop }) {
  const weapon = attackerWeapon(game, hit.attacker);
  const color = weapon ? sparkColorOf(game, hit.attacker) : COLORS.gold;
  const heavy = hitstop >= 9;
  shake(game, shakeAmount(hitstop), hitstop + 2);
  addImpact(game, {
    x: hit.x,
    y: hit.y,
    big: heavy,
    color,
    bladed: !!(weapon && weapon.bladed),
    direction,
  });
  addSparks(game, { x: hit.x, y: hit.y, count: heavy ? 10 : 6, color, speed: heavy ? 3.2 : 2.4 });
  heavyImpact(game, hit);

  return color;
}

export function showBigHit(game, hit, { direction, hitstop, color }) {
  const huge = hitstop >= 11;
  if (!hit.move.hasOwnLight) {
    addRing(game, { x: hit.x, y: hit.y, color });
  }

  if (huge || hit.move.launch) {
    addSpeedLines(game, hit.x, hit.y);
  }

  punch(game, {
    x: hit.x - game.camera.x,
    y: hit.y,
    time: huge ? 10 : 7,
    kickX: direction * (huge ? 2 : 1.2),
    kickY: 0,
  });
}

// the numbers of blows on one who stands far over the heroes would hide its face, so they come up on
// the side away from who struck it; those that count double as it rests are written largest, and leap
// up over its head with a fine line round them
const BESIDE_IT = { over: 48, aside: 27 };
const OVER_IT = { over: 64, aside: 20 };

const placeBeside = (target, { over, aside }, { direction, y }) => ({
  x: target.x + direction * aside,
  y: Math.min(y - 6, target.y - over),
});

function lookBeside(game, target, { direction, y }) {
  if (target.hp <= 0) {
    return { x: besideBody(game, target), y: target.y - OVER_IT.over };
  }

  return ringsOut(target)
    ? { size: 3, rise: 1.2, fine: true, ...placeBeside(target, OVER_IT, { direction, y }) }
    : placeBeside(target, BESIDE_IT, { direction, y });
}

function numberPlace(game, { target, ...hit }, { direction }) {
  const y = hit.numberY ?? hit.y;

  return target.def?.inPools ? lookBeside(game, target, { direction, y }) : { y: y - 6 };
}

export function showDamageNumber(game, hit, { direction, damage }) {
  if (!game.settings.numbers) {
    return;
  }

  const color = damageNumberColor(hit.attacker, damage);
  const size = isPlayer(hit.attacker) && damage >= 14 ? 2 : 1;
  if (isGathered(game)) {
    addToRow(game, hit, { direction, damage, color, size });
    return;
  }

  game.floaters.push({
    x: hit.x + randomBetween(-3, 3),
    text: String(Math.round(damage)),
    color,
    time: 0,
    size,
    ...numberPlace(game, hit, { direction }),
    vx: direction * 0.25,
  });
}

export function feelHit(game, hit, { direction, big, damage }) {
  if (isPlayer(hit.attacker)) {
    buzz(game, big ? 'bigHit' : 'hit');
  }

  if (isPlayer(hit.target)) {
    game.hurtFlash = 14;
    game.hurtWash = washOf(game, damage);
    buzz(game, 'hurt');
    punch(game, {
      x: hit.target.x - game.camera.x,
      y: hit.target.y - 18,
      time: 6,
      kickX: -direction * 1.5,
      kickY: 0,
    });
  }
}
