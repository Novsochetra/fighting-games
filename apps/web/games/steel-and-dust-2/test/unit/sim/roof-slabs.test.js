import { beforeEach, describe, expect, it } from 'vitest';
import { SLAB } from '../../../src/data/slabs.js';
import { slabDecks, stonesDrop } from '../../../src/sim/hazards/roof-slabs.js';
import { updateEffects } from '../../../src/sim/fx/update-effects.js';
import { createSlabs, updateSlabs } from '../../../src/sim/hazards/slabs.js';
import { updateLoot } from '../../../src/sim/items/loot.js';
import { updatePickups } from '../../../src/sim/items/pickups.js';
import { floorBelow } from '../../../src/sim/stage/terrain.js';
import { createLootGame, piece, soundKeys, spawnEnemy } from '../../support/loot-game.js';

const SPOT = 250;
const RISE = 80;

function roofGame() {
  const { game, sounds } = createLootGame();
  const floor = game.player.y;
  game.slabs = createSlabs([{ x: SPOT, y: floor - RISE, art: 'dress/weak', halfWidth: 24 }]);
  game.terrain = { ...game.terrain, platforms: [...slabDecks(game.slabs)] };
  game.player.x = SPOT - 120;

  return { game, sounds, slab: game.slabs[0], floor };
}

function comeDown(game, raider, y) {
  Object.assign(raider, { x: SPOT, y: y - 12, vy: 4, airborne: true, state: 'juggle' });
  updateSlabs(game);
  Object.assign(raider, { y, vy: 0, airborne: false, state: 'down' });
  updateSlabs(game);
}

describe('the weak stones of a roof', () => {
  let scene;
  beforeEach(() => {
    scene = roofGame();
  });

  it('are a deck over the bay until they go', () => {
    const { game, slab, floor } = scene;
    expect(floorBelow(game.terrain, SPOT, 0)).toBe(floor - RISE);

    slab.state = 'cracking';
    for (let i = 0; i < SLAB.crack; i++) {
      updateSlabs(game);
    }

    expect(slab.state).toBe('breaking');
    expect(floorBelow(game.terrain, SPOT, 0)).toBe(floor);
  });

  it('crack under a raider thrown on them, but not under one thrown about on the floor below', () => {
    const { game, slab, floor } = scene;
    const raider = spawnEnemy(game, 'grunt', SPOT);

    comeDown(game, raider, floor);
    expect(slab.state).toBe('whole');

    comeDown(game, raider, slab.y);
    expect(slab.state).toBe('cracking');
  });

  it('crack under a hero who stays on them, but not under one who only hops over', () => {
    const { game, slab } = scene;
    const stay = (ticks) => {
      for (let i = 0; i < ticks; i++) {
        updateSlabs(game);
      }
    };

    Object.assign(game.player, { x: SPOT, y: slab.y });
    stay(SLAB.holds - 2);
    game.player.airborne = true;
    stay(1);
    game.player.airborne = false;
    stay(SLAB.holds - 2);
    expect(slab.state).toBe('whole');

    stay(2);
    expect(slab.state).toBe('cracking');
  });

  it('bear a raider who walks on them', () => {
    const { game, slab } = scene;
    spawnEnemy(game, 'grunt', SPOT).y = slab.y;
    for (let i = 0; i < SLAB.holds * 4; i++) {
      updateSlabs(game);
    }

    expect(slab.state).toBe('whole');
  });

  it('drop a raider hurt and for a bonus, and the hero unhurt, down into the bay', () => {
    const { game, sounds, slab } = scene;
    const raider = spawnEnemy(game, 'juggernaut', SPOT + 8);
    const below = spawnEnemy(game, 'grunt', SPOT);
    raider.y = slab.y;
    Object.assign(game.player, { x: SPOT - 8, y: slab.y });
    const { score } = game;
    const { hp } = game.player;
    Object.assign(slab, { state: 'cracking', time: SLAB.crack - 1 });
    updateSlabs(game);

    expect(raider.airborne).toBe(true);
    expect(raider.hp).toBeLessThan(raider.maxHp);
    expect(raider.removed).toBeFalsy();
    expect(game.score).toBeGreaterThanOrEqual(score + SLAB.fallBonus);
    expect(game.player).toMatchObject({ airborne: true, hp, x: SPOT - 8 });
    expect(below).toMatchObject({ hp: below.maxHp, airborne: false });
    expect(soundKeys(sounds)).toContain('crumble');
    expect(game.particles.some(({ kind }) => kind === 'lump')).toBe(true);
  });

  it.each([60, 80, 140])(
    'fall till their feet are on a floor %i under them, and no lower',
    (rise) => {
      const { game, slab, floor } = scene;
      Object.assign(slab, { y: floor - rise, state: 'cracking', time: SLAB.crack - 1 });
      slab.deck.y = slab.y;
      updateSlabs(game);
      const feet = [];
      while (slab.state === 'breaking') {
        feet.push(slab.y + stonesDrop(slab) + SLAB.foot);
        updateSlabs(game);
      }

      expect(slab.state).toBe('broken');
      expect(Math.max(...feet)).toBeLessThanOrEqual(floor);
      expect(feet.slice(-SLAB.strikes)).toEqual([floor, floor]);
      expect(feet.every((foot, i) => !i || foot >= feet[i - 1])).toBe(true);
    },
  );

  it('burst where they land, with a thud and dust, and lumps that lie there a second', () => {
    const { game, sounds, slab, floor } = scene;
    Object.assign(slab, { state: 'cracking', time: SLAB.crack - 1 });
    updateSlabs(game);
    game.particles = [];
    sounds.length = 0;
    while (slab.state === 'breaking') {
      updateSlabs(game);
    }

    expect(soundKeys(sounds)).toEqual(['heavy']);
    expect(game.camera.shakeTime).toBeGreaterThan(0);
    expect(
      game.particles.filter(({ kind }) => kind === 'dust').every(({ y }) => y >= floor - 2),
    ).toBe(true);

    for (let i = 0; i < 60; i++) {
      updateEffects(game);
    }

    const lying = game.particles.filter(({ kind, resting }) => kind === 'lump' && resting);
    expect(lying.length).toBeGreaterThan(3);
    expect(lying.every(({ y }) => y === floor)).toBe(true);
  });

  it('take what lay on them down to the floor, and leave what lies on the roof beside them', () => {
    const { game, slab, floor } = scene;
    game.terrain.platforms.push({ x: SPOT + 24, y: slab.y, width: 60, kind: 'tile' });
    const lies = { y: slab.y, landed: true, time: 40 };
    game.loot = [-20, 0, 15, 60].map((off) => piece({ ...lies, x: SPOT + off }));
    game.pickups = [{ x: SPOT - 8, y: slab.y - 6, vy: 0, item: 'ration', time: 9, landed: true }];
    game.chests = [
      { x: SPOT, y: slab.y, vy: 0, time: 40, landedAt: 38, contents: [], spilled: false },
    ];

    Object.assign(slab, { state: 'cracking', time: SLAB.crack - 1 });
    updateSlabs(game);
    for (let i = 0; i < 90; i++) {
      updateLoot(game);
      updatePickups(game);
    }

    expect(game.loot.map(({ y }) => y)).toEqual([floor, floor, floor, slab.y]);
    expect(game.loot.every(({ landed }) => landed)).toBe(true);
    expect(game.pickups[0]).toMatchObject({ y: floor - 6, landed: true });
    expect(game.chests[0].y).toBe(floor);
  });
});
