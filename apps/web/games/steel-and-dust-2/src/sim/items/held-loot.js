import { COLORS } from '../../art/colors.js';
import { heroNear } from '../coop/heroes.js';
import { clearOfThumbs, onScreen } from '../fighters/arena-bounds.js';
import { addFloatText } from '../fx/effects.js';
import { callLoot } from '../stage/loot-call.js';
import { currentZone } from '../stage/mission.js';
import { groundAt } from '../stage/terrain.js';
import { dropChest } from './loot-chest.js';

// how far from the hero his chest comes up, and how high over it the points stand
const BY_HERO = 34;
const POINTS_UP = 66;
const EDGE = 20;
// half of the chest, and how far off a floor is looked for that holds all of it
const HALF = 15;
const SEARCHES = 60;

// while a boss who yields is on his way to be stone (`yields.holdsLoot`), nothing is spilled over him and
// no number is written on him: what falls is kept for him to end with
const holder = ({ boss }) => (boss?.def.yields?.holdsLoot && boss.yielding) || null;

export function holdsLoot(game) {
  const yielding = holder(game);

  return Boolean(yielding && !yielding.gaveLoot);
}

export function holdLoot(game, { points, kinds }) {
  const yielding = holder(game);
  const { held = { points: 0, kinds: [] } } = yielding;
  yielding.held = { points: held.points + points, kinds: [...held.kinds, ...kinds] };
}

const inReach = (game, x) => onScreen(game, clearOfThumbs(game, x), EDGE);

const isLevel = ({ terrain }, x) => groundAt(terrain, x - HALF) === groundAt(terrain, x + HALF);

// over the end of a floor one of its feet would stand on air
function levelNear(game, x) {
  for (let step = 0; step <= SEARCHES; step++) {
    const spot = [x - step, x + step].find(
      (place) => place === inReach(game, place) && isLevel(game, place),
    );
    if (spot !== undefined) {
      return spot;
    }
  }

  return x;
}

// by the hero, on the side away from him who is stone, and never on him or under a phone's buttons
function placeFor(game, boss) {
  const { x } = heroNear(game, boss.x);
  const away = x < boss.x ? -1 : 1;
  const { chestOff } = boss.def.yields;
  const niche = currentZone(game)?.niche ?? boss;
  const wished = x + away * BY_HERO;
  const clear = away * Math.max(away * (wished - niche.x), chestOff) + niche.x;

  return levelNear(game, inReach(game, clear));
}

// he is stone: all that was kept comes up in one chest, and only now runs the time to fetch it
export function releaseLoot(game, boss) {
  const { held } = boss.yielding;
  boss.yielding.gaveLoot = true;
  if (!held) {
    return;
  }

  const x = placeFor(game, boss);
  const y = groundAt(game.terrain, x);
  dropChest(game, { x, y, contents: held.kinds });
  addFloatText(game, { x, y: y - POINTS_UP, text: `+${held.points}`, color: COLORS.gold });
  game.lootTime = 1;
  callLoot(game);
}
