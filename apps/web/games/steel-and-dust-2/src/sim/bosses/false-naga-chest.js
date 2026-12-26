import { COLORS } from '../../art/colors.js';
import { CHEST_DROP } from '../../data/loot.js';
import { lastOf } from '../../lib/lists.js';
import { showBanner } from '../fx/effects.js';
import { stoneShot } from '../hazards/false-naga-decks.js';
import { dropChest } from '../items/loot-chest.js';
import { chestContents } from '../items/loot-drops.js';
import { chestSpot } from './false-naga-places.js';
import { shareOf, smooth } from './false-naga-timeline.js';

// the chest on its way: under the paving's top as it starts, over it as the water lets it down
const RISES = { from: 6, until: 30, under: 28, over: 12 };
const SETS_DOWN = 36;
export const CHEST_TICKS = 50;

// the loot time waits for the water it held back, which brings its chest up last
export const isYetToFree = ({ boss }) =>
  Boolean(boss?.def.inPools && boss.yielding && !boss.yielding.isFree);

// how high over the paving the chest stands on its column of water on tick `time`, less than nothing
// while the paving hides it, or null once it is on the stones
export function chestHeight(time) {
  if (time >= SETS_DOWN) {
    return null;
  }

  return Math.round((RISES.over + RISES.under) * smooth(shareOf(RISES, time)) - RISES.under);
}

export function raiseChest(game, boss) {
  const at = chestSpot(game);
  game.projectiles.push(stoneShot(boss, { kind: 'falseNagaChest', ...at, direction: 1 }));
  game.io.sfx('tide', false, { x: at.x, dir: 1 });
}

function setDown(game, { x, y }) {
  const { boss } = game;
  boss.yielding.isFree = true;
  dropChest(game, { x, y, contents: chestContents(CHEST_DROP.missionBoss) });
  Object.assign(lastOf(game.chests), { y: y - RISES.over, vy: 0 });
  showBanner(game, {
    text: 'Grab the loot',
    color: COLORS.gold,
    time: 90,
    place: boss.def.yields.place,
  });
}

export function bringChest(game, chest) {
  if (chest.time === RISES.from) {
    game.io.sfx('splash', false, { x: chest.x });
  }

  if (chest.time === SETS_DOWN) {
    setDown(game, chest);
  }
}
