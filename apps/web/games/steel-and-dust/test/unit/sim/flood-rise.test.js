import { describe, expect, it } from 'vitest';
import { FLOOD } from '../../../src/data/flood.js';
import { raise, settleFloods } from '../../../src/sim/hazards/flood-rise.js';
import { createFloodGame, rowAt, standingFlood } from '../../support/flood-game.js';
import { soundKeys, spawnEnemy } from '../../support/loot-game.js';

const twoLevels = { levels: [rowAt(-8), rowAt(14)], floors: [rowAt(0)] };

// nobody is left standing, so the only wave is behind the hero
function wonGame(heroAt) {
  const made = createFloodGame(-8, { flood: twoLevels });
  Object.assign(made.hero, heroAt);

  return made;
}

function ticksUntil(done, step) {
  let ticks = 0;
  while (!done() && ticks < 3000) {
    step();
    ticks++;
  }

  return ticks;
}

describe('a rise', () => {
  it('is told by a surge from the left, and waits for its crest to pass the heroes', () => {
    const { game, sounds, flood } = wonGame({ x: 400, y: rowAt(16) });
    raise(game, flood);
    expect(soundKeys(sounds)).toEqual(['tide']);
    expect(flood.surge.x).toBeLessThan(game.camera.x);

    const waited = ticksUntil(
      () => !flood.surge.leads,
      () => raise(game, flood),
    );
    expect(waited).toBeGreaterThan(50);
    expect(flood.level).toBeCloseTo(rowAt(-8), 0);
    expect(flood.surge.x).toBeGreaterThan(400);
  });

  it('comes to its level and stays there', () => {
    const { game, flood } = wonGame({ x: 400, y: rowAt(16) });
    ticksUntil(
      () => flood.level === rowAt(14),
      () => raise(game, flood),
    );
    expect(flood.level).toBe(rowAt(14));
    raise(game, flood);
    expect([flood.level, flood.surge]).toEqual([rowAt(14), null]);
  });

  it('never takes a hero off his feet, but waits till he has climbed on', () => {
    const { game, flood, hero } = wonGame({ x: 100, y: rowAt(0) });
    for (let i = 0; i < 2000; i++) {
      raise(game, flood);
    }

    expect(rowAt(0) - flood.level).toBeCloseTo(FLOOD.wade - 1);

    Object.assign(hero, { x: 400, y: rowAt(16) });
    for (let i = 0; i < 2000; i++) {
      raise(game, flood);
    }

    expect(flood.level).toBe(rowAt(14));
  });

  it('only creeps while the wave stands, with no surge', () => {
    const { game, sounds, flood } = wonGame({ x: 400, y: rowAt(16) });
    spawnEnemy(game, 'grunt', 300);
    for (let i = 0; i < 600; i++) {
      raise(game, flood);
    }

    expect(sounds).toEqual([]);
    expect(rowAt(-8) - flood.level).toBeGreaterThan(0.5);
    expect(rowAt(-8) - flood.level).toBeLessThan(3);
  });
});

describe('the tour setting a hero down', () => {
  it('finds the water as a run would, up or down, and nothing under way', () => {
    const { game, flood } = createFloodGame(-8, {
      flood: { ...twoLevels, places: [110], leave: 900, limits: [rowAt(4), -Infinity] },
    });
    settleFloods(game, 1000);
    expect(flood).toMatchObject({ level: rowAt(14), target: rowAt(14), surge: null });

    settleFloods(game, 200);
    expect(flood.level).toBe(rowAt(-8));
  });
});

describe('the water of a zone nobody has come to yet', () => {
  // the hero's own zone at `rise`, joined on foot to one that starts at 8
  function joinedGame(rise, ahead = {}) {
    const { game, sounds, flood } = createFloodGame(rise, { flood: { to: 600 } });
    const next = standingFlood(8, {
      zone: 1,
      from: 600,
      joined: { before: true, after: false },
      ...ahead,
    });
    game.terrain.floods.push(next);

    return { game, sounds, flood, next };
  }

  it('lies level with the one before it while that is lower, so the road shows no step', () => {
    const { game, sounds, flood, next } = joinedGame(-8);
    raise(game, next);
    expect(next.level).toBe(rowAt(-8));

    flood.level = rowAt(4);
    raise(game, next);
    expect(next.level).toBe(rowAt(4));
    expect(sounds).toEqual([]);
  });

  it('never stands over its own first level, and climbs to it once a hero comes, untold', () => {
    const { game, sounds, flood, next } = joinedGame(4);
    flood.level = rowAt(20);
    raise(game, next);
    expect(next.level).toBe(rowAt(8));

    flood.level = rowAt(4);
    raise(game, next);
    game.stage.zoneIndex = 1;
    ticksUntil(
      () => next.level === rowAt(8),
      () => raise(game, next),
    );
    expect(next.level).toBe(rowAt(8));
    expect(sounds).toEqual([]);
  });

  it('keeps its own level beyond a lake or a ride', () => {
    const beyondLake = joinedGame(-8);
    beyondLake.flood.lake = true;
    raise(beyondLake.game, beyondLake.next);
    expect(beyondLake.next.level).toBe(rowAt(8));

    const beyondRide = joinedGame(-8, { joined: { before: false, after: false } });
    raise(beyondRide.game, beyondRide.next);
    expect(beyondRide.next.level).toBe(rowAt(8));
  });
});
