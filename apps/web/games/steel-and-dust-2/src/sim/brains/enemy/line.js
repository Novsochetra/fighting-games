import { heroNear } from '../../coop/heroes.js';
import { onOneLevel } from '../../fighters/terrain-motion.js';
import { ledgeBehind } from './climb.js';
import { farOf, isAtIt, lineOf, sideOf, sidesOf } from './line-order.js';
import { standStill, walk } from './movement.js';

// one this near his place stands
const THERE = 3;
// a hero on another level is not waited for: the first of them comes on as near as this
const COMES_UP = 18;
// ticks before he tries again to back off where he could not
const BARRED = 45;
// so near he makes room for one behind him who has none
const CLOSEST = 42;

// a whole side comes on a step and draws back again, one after the other, so that nobody stands
// about; the two sides do not do it together
function paceOf({ tickCount }, { place, side }, { every, step, after }) {
  const beat = Math.floor((tickCount - place * after + (side < 0 ? 0 : every / 2)) / every);

  return beat % 2 ? step : 0;
}

function firstPlace(game, raider, { hero, rule, place }) {
  const isLevel = onOneLevel(game.terrain, raider, hero);

  return (
    (isLevel ? rule.first : COMES_UP) + paceOf(game, { place, side: sideOf(raider, hero) }, rule)
  );
}

const roomOf = ({ def }, { apart, boardApart }) => (def.woodBoard ? boardApart : apart);

const roomBetween = (one, other, rule) => Math.max(roomOf(one, rule), roomOf(other, rule));

// how far from the hero he waits: behind those who have waited longer, each with room about him. On the
// way there he lets the one before him go ahead (`behind`)
function waitsAt(game, raider, { rule, hero, own }) {
  const busy = own.filter(isAtIt).length;
  const place = own.indexOf(raider);
  const room = (i) => roomBetween(own[i], own[i - 1], rule);
  let far = firstPlace(game, raider, { hero, rule, place });
  for (let i = busy + 1; i <= place; i++) {
    far += room(i);
  }

  const ahead = place > 0 ? farOf(own[place - 1], hero) + room(place) : 0;
  const isAhead = ahead < farOf(raider, hero) + 2 * rule.apart;
  const behind = isAhead ? ahead : 0;
  const least = raider.def.ranged ? raider.def.keepAway[0] : 0;

  return { place: Math.max(far, least, place === busy ? behind : 0), behind };
}

// at a wall, the water's edge or the end of the picture he does not back on the spot
function backsInVain({ terrain }, raider) {
  const { ai, x, state, walkDirection } = raider;
  const isVain = state === 'walk' && walkDirection < 0 && Math.abs(x - ai.lineX) < 0.1;

  return isVain || ledgeBehind(terrain, raider);
}

// how much too near the one behind him stands who has no room to back off, or null with none there
function pressedBy(raider, { rule, hero, own }) {
  const next = own[own.indexOf(raider) + 1];
  if (!next || !(next.ai.barred > 0)) {
    return null;
  }

  return roomBetween(raider, next, rule) - (farOf(next, hero) - farOf(raider, hero));
}

function markBarred(game, raider, { isTooNear, pressed }) {
  const { ai } = raider;
  const isBarred = isTooNear && (pressed !== null || backsInVain(game, raider));
  ai.barred = isBarred ? BARRED : Math.max(0, (ai.barred ?? 0) - 1);
  ai.lineX = raider.x;

  return ai.barred > 0;
}

// on a road that asks (`crew.line`) those without a turn wait in a line on each side of the hero and
// never stand still for long: true when it placed him
export function keepLine(game, raider, distance) {
  const rule = lineOf(game);
  if (!rule || raider.hasToken || raider.ai.comesOut) {
    return false;
  }

  const line = { rule, hero: heroNear(game, raider.x), own: sidesOf(game, raider).own };
  const { place, behind } = waitsAt(game, raider, line);
  const pressed = pressedBy(raider, line);
  const isTooNear = distance < place - THERE;
  const isBarred = markBarred(game, raider, { isTooNear, pressed });

  if (distance > Math.max(place, behind) + THERE || (pressed > 0 && distance > CLOSEST)) {
    walk(raider, 1, 1);
  } else if (isTooNear && !isBarred) {
    walk(raider, -1, 1);
  } else {
    standStill(raider);
  }

  return true;
}
