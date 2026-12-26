import { BASIN } from '../../data/basins.js';
import { FLOOD } from '../../data/flood.js';
import { waterAt } from '../../data/missions/moats.js';
import { heroesOf, inFight } from '../coop/heroes.js';
import { floorBelow, groundAt } from '../stage/terrain.js';

const levelAfter = ({ levels }, done) => levels[Math.min(done, levels.length - 1)];

// water that comes back waits, a wading depth over his floor, for a hero still down in the basin
function heldRow(game, { from, to }) {
  const floors = heroesOf(game)
    .filter((hero) => inFight(hero) && hero.x >= from && hero.x < to)
    .map((hero) => floorBelow(game.terrain, hero.x, hero.y));

  return Math.max(-Infinity, ...floors) - FLOOD.wade + 1;
}

function goalOf(game, basin) {
  const { level, target } = basin;

  return target < level ? Math.min(level, Math.max(target, heldRow(game, basin))) : target;
}

function stir({ terrain, tickCount: tick }, basin) {
  if (tick % BASIN.stirEvery) {
    return;
  }

  const x = basin.from + ((tick * 37) % Math.max(1, basin.to - basin.from));
  if (waterAt(terrain, x) || groundAt(terrain, x) > basin.level) {
    basin.stirs.push({ kind: 'ring', x, time: 0 });
  }
}

function head(game, basin, target) {
  const { from, to } = basin;
  if (Math.abs(basin.target - target) >= BASIN.heardFrom) {
    game.io.sfx('tide', false, { x: (from + to) / 2, vol: BASIN.heardAt });
  }

  basin.target = target;
}

// a basin goes to the level the waves behind it have earned, up or down, and never back to an
// earlier one, as when the heroes ride out of its zone
export function fillBasin(game, basin, done) {
  basin.done = Math.max(basin.done, done);
  head(game, basin, levelAfter(basin, basin.done));

  const gap = goalOf(game, basin) - basin.level;
  if (gap !== 0) {
    basin.level += Math.sign(gap) * Math.min(basin.pace, Math.abs(gap));
    stir(game, basin);
  }
}

// at once as a hero set down on the road would find it (settleFloods)
export function settleBasin(basin, done) {
  const level = levelAfter(basin, done);
  Object.assign(basin, { done, level, target: level, stirs: [] });
}
