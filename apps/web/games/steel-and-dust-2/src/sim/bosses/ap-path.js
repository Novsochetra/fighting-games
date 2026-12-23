import { AP_SWOOP } from '../../data/ap.js';
import { clamp, smoothstep } from '../../lib/math.js';
import { arenaBounds } from '../fighters/arena-bounds.js';
import { floorBelow, groundAt } from '../stage/terrain.js';
import { thicketsBetween } from './ap-thorns.js';

const ONTO_DECK = 8;
const FEELS = { ahead: 40, step: 2 };
// she clears a lintel's top by this much, and starts to rise a slope's length before it
const OVER_LEDGE = 24;
const LEAST_DIVE = 6;
const BEFORE_THORNS = 10;

const isOnDeck = (terrain, hero, floor) => floor < groundAt(terrain, hero.x) - ONTO_DECK;

// so far over the ground, rising ahead of every step up in it
export function overGround(terrain, x, over) {
  let y = Infinity;
  for (let off = -FEELS.ahead; off <= FEELS.ahead; off += FEELS.step) {
    y = Math.min(y, groundAt(terrain, x + off) - over + Math.abs(off));
  }

  return y;
}

const outside = (x, { x: left, width }) => Math.max(left - x, x - left - width, 0);

const overRoof = (roof, x) => (roof ? roof.y - OVER_LEDGE + outside(x, roof) : Infinity);

export const roofOver = ({ platforms }, { x, y }) =>
  platforms.find((ledge) => outside(x, ledge) === 0 && ledge.y < y - AP_SWOOP.over) ?? null;

function divesWithin(first, boss) {
  const room = first ? Math.abs(first.x - boss.x) - BEFORE_THORNS : AP_SWOOP.dive;

  return clamp(room, LEAST_DIVE, AP_SWOOP.dive);
}

// the way of a swoop from where she is through her prey: down at once to head height, level along the
// ground (or along the ledge her prey stands on) till she is past, then up and out. A hero under a
// lintel is out of it, as she has to skim over the stone; but thorns between them draw her in low
// whatever stands there. `caughtBy` is the first thicket she drags her light across
export function swoopPath(game, boss, prey) {
  const { terrain } = game;
  const direction = boss.facing;
  const floor = floorBelow(terrain, prey.x, prey.y);
  const { min, max } = arenaBounds(game, boss);
  const level = clamp(prey.x + direction * AP_SWOOP.past, min, max);
  const between = thicketsBetween(game, boss.x, prey.x);
  const path = {
    direction,
    from: { x: boss.x, y: boss.y },
    dive: divesWithin(thicketsBetween(game, boss.x, level)[0], boss),
    level,
    end: clamp(level + direction * AP_SWOOP.climb, min, max),
    deck: isOnDeck(terrain, prey, floor) ? floor - AP_SWOOP.over : null,
    roof: between.length ? null : roofOver(terrain, prey),
  };

  return { ...path, caughtBy: firstCatch(game, path) };
}

export function pathY(game, path, x) {
  const { from, direction, dive, level, deck, roof } = path;
  const low = deck ?? Math.min(overGround(game.terrain, x, AP_SWOOP.over), overRoof(roof, x));
  const down = smoothstep(((x - from.x) * direction) / dive);
  const out = smoothstep(((x - level) * direction) / AP_SWOOP.climb);

  return from.y + (low - from.y) * down * (1 - out);
}

const dragsOver = (game, path, fence) => pathY(game, path, fence.x) > fence.y - AP_SWOOP.drags;

const firstCatch = (game, path) =>
  thicketsBetween(game, path.from.x, path.end).find((fence) => dragsOver(game, path, fence)) ??
  null;

const MARK_EVERY = 8;
const MARKED = 10;

// spots along the way she will come, from under her to where she is out of it or caught
export function marksOf(game, path) {
  const { from, direction, caughtBy, level } = path;
  const length = Math.abs((caughtBy?.x ?? level) - from.x);
  const count = Math.max(0, Math.floor((length - MARKED) / MARK_EVERY));

  return Array.from({ length: count + 1 }, (_, i) => {
    const x = from.x + direction * Math.min(length, MARKED + i * MARK_EVERY);

    return { x, y: pathY(game, path, x) };
  });
}
