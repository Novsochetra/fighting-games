import { describe, expect, it } from 'vitest';
import { BASIN } from '../../../src/data/basins.js';
import { FLOOD } from '../../../src/data/flood.js';
import { fillBasin, settleBasin } from '../../../src/sim/hazards/basins.js';
import { nearestShore } from '../../../src/sim/hazards/flood-shore.js';
import { placeOf, standingRoad } from '../../support/basin-road.js';
import { createFloodGame, rowAt } from '../../support/flood-game.js';
import { soundKeys } from '../../support/loot-game.js';

// the lab's road, the hero on dry ground over its pools
function basinGame() {
  const { mission, floods, terrain } = standingRoad();
  const { game, sounds, hero } = createFloodGame(0);
  Object.assign(game, { terrain });
  Object.assign(hero, { x: placeOf(mission, 1, 4), y: rowAt(48), airborne: false });

  return { game, sounds, hero, mission, pools: floods.slice(-3) };
}

function fill(game, pool, { done, ticks = 400 }) {
  for (let i = 0; i < ticks; i++) {
    game.tickCount++;
    fillBasin(game, pool, done);
  }
}

describe('a basin', () => {
  it('fills and empties to the level its waves have earned, and is heard once', () => {
    const { game, sounds, pools } = basinGame();
    const [filling, draining] = pools;
    fill(game, filling, { done: 0 });
    expect([filling.level, soundKeys(sounds)]).toEqual([rowAt(0), []]);

    fill(game, filling, { done: 1 });
    expect([filling.level, soundKeys(sounds)]).toEqual([rowAt(36), ['tide']]);

    fill(game, draining, { done: 2 });
    expect(draining.level).toBe(draining.bed);
  });

  it('goes a little at a time, its face stirred with rings, and is still again at its level', () => {
    const { game, pools } = basinGame();
    const [pool] = pools;
    fill(game, pool, { done: 1, ticks: 30 });
    expect(pool.level).toBeCloseTo(rowAt(0) - 30 * BASIN.pace);
    expect(pool.stirs.length).toBeGreaterThan(0);

    fill(game, pool, { done: 1 });
    const stirred = pool.stirs.length;
    fill(game, pool, { done: 1 });
    expect(pool.stirs).toHaveLength(stirred);
  });

  it('never goes back to an earlier level', () => {
    const { game, pools } = basinGame();
    fill(game, pools[0], { done: 1 });
    fill(game, pools[0], { done: 0 });
    expect(pools[0].level).toBe(rowAt(36));
  });

  it('waits at a wading depth for a hero still on its bed', () => {
    const { game, hero, mission, pools } = basinGame();
    Object.assign(hero, { x: placeOf(mission, 1, 12), y: rowAt(0) });
    fill(game, pools[0], { done: 1 });
    expect(rowAt(0) - pools[0].level).toBe(FLOOD.wade - 1);

    Object.assign(hero, { x: placeOf(mission, 1, 4), y: rowAt(48) });
    fill(game, pools[0], { done: 1 });
    expect(pools[0].level).toBe(rowAt(36));
  });

  it('stands at once where a hero set down on the road would find it', () => {
    const [pool] = basinGame().pools;
    settleBasin(pool, 2);
    expect(pool).toMatchObject({ level: rowAt(36), target: rowAt(36), done: 2, stirs: [] });
    settleBasin(pool, 0);
    expect(pool.level).toBe(rowAt(0));
  });
});

describe('the way out of a basin', () => {
  const shoreFrom = (block, { zone = 1 } = {}) => {
    const { game, mission } = basinGame();
    const at = (spot) => placeOf(mission, zone, spot);
    const body = { x: at(block), min: at(block) - 300, max: at(block) + 300 };
    const { y, x } = nearestShore(game.terrain, body);

    return { rise: 184 - y, block: (x - at(0)) / 16 };
  };

  it('is up on the wall round it, the way on before the way back', () => {
    const shore = shoreFrom(58);
    expect(shore.rise).toBe(48);
    expect(shore.block).toBeGreaterThan(60);
  });

  it('is never down into the empty basin beside it', () => {
    const shore = shoreFrom(34);
    expect(shore.rise).toBe(48);
    expect(shore.block).toBeLessThan(33);
  });

  it('is the shallow it runs over, where there is one', () => {
    expect(shoreFrom(58, { zone: 0 }).rise).toBe(48);
  });
});
