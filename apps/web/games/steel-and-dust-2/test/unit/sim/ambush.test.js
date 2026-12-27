import { describe, expect, it } from 'vitest';
import { FX_COLORS } from '../../../src/art/fx-colors.js';
import { BURROW, DROP } from '../../../src/data/ambush.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { tunnelMound } from '../../../src/sim/hazards/mounds.js';
import {
  burrowSpot,
  dropSpot,
  pendingAmbushes,
  startAmbush,
} from '../../../src/sim/stage/ambush.js';
import { createPlayingGame } from '../../support/test-game.js';

function gameAt(heroX, arena = { left: 0, right: 384 }) {
  const game = createPlayingGame();

  game.arena = arena;
  game.player.x = heroX;

  return game;
}

describe('where an ambushing raider comes in', () => {
  it('drops beside the hero on either side, then on top of them, then further out', () => {
    const game = gameAt(190);
    expect([0, 1, 2, 3, 4].map((slot) => dropSpot(game, slot))).toEqual([
      190 - DROP.gap,
      190 + DROP.gap,
      190,
      190 - DROP.gap * 2,
      190 + DROP.gap * 2,
    ]);
  });

  it('drops inside the screen even beside a hero at its edge', () => {
    const game = gameAt(20);
    expect(dropSpot(game, 0)).toBeGreaterThanOrEqual(18);
    expect(dropSpot(gameAt(370), 1)).toBeLessThanOrEqual(384 - 18);
  });

  it("digs in just inside the screen's edges in turn, wherever the hero stands", () => {
    const game = gameAt(100);
    expect(burrowSpot(game, 0)).toBe(BURROW.inset);
    expect(burrowSpot(game, 1)).toBe(384 - BURROW.inset);
    const scrolled = gameAt(900, { left: 600, right: 600 + 384 * 3 });
    scrolled.camera.x = 700;
    expect(burrowSpot(scrolled, 0)).toBe(700 + BURROW.inset);
  });
});

describe('a raider that digs itself in on a road of stone', () => {
  const EARTH = [
    [60, 130],
    [200, 260],
  ];
  const digIn = (heroX) => {
    const game = gameAt(heroX);
    const mounds = [];
    startAmbush(game, { kind: 'scorpion', ambush: 'burrow', slot: 0, side: -1, earth: EARTH });
    const [mound] = game.projectiles;
    for (let i = 0; i < 400 && !mound.dead; i++) {
      mound.time++;
      tunnelMound(game, mound);
      mounds.push(mound.x);
    }

    return { game, least: Math.min(...mounds), most: Math.max(...mounds) };
  };

  it('keeps to the stretch of earth nearest the hero, and bursts out of it', () => {
    const { game, least, most } = digIn(320);
    expect(least).toBeGreaterThanOrEqual(200);
    expect(most).toBeLessThanOrEqual(260);

    const [scorpion] = game.fighters.filter(({ kind }) => kind === 'scorpion');
    expect(scorpion.x).toBeGreaterThan(210);
    expect(scorpion.x).toBeLessThan(250);
    expect(digIn(40).most).toBeLessThanOrEqual(130);
  });

  // Bug: a hero who ran on left the mound behind on its earth, and its raider never came
  it('comes the way any raider does once the hero has left all of its earth behind', () => {
    const game = gameAt(320);
    startAmbush(game, {
      kind: 'scorpion',
      ambush: 'burrow',
      slot: 0,
      side: -1,
      earth: [[60, 130]],
    });
    const [mound] = game.projectiles;
    Object.assign(game, { arena: { left: 0, right: 2000 }, camera: { ...game.camera, x: 200 } });
    game.player.x = 400;
    tunnelMound(game, mound);

    const [scorpion] = game.fighters.filter(({ kind }) => kind === 'scorpion');
    expect(mound.dead).toBe(true);
    expect(scorpion).toMatchObject({ entering: true, facing: 1 });
    expect(scorpion.x).toBeLessThan(200);
  });
});

describe('the earth a raider digs through', () => {
  const thrown = (missionIndex) => {
    const game = gameAt(190);
    Object.assign(game, { missionIndex });
    startAmbush(game, { kind: 'scorpion', ambush: 'burrow', slot: 0, side: -1 });
    const [mound] = game.projectiles;
    for (let i = 0; i < 400 && !mound.eruptAt; i++) {
      mound.time++;
      tunnelMound(game, mound);
    }

    return {
      look: mound.look,
      burst: game.summons.find(({ kind }) => kind === 'burst').sprite,
      dust: new Set(game.particles.map(({ color }) => color)),
    };
  };

  it("is the road's own where it has some, and sand on every other road", () => {
    const own = MISSIONS.findIndex(({ mounds }) => mounds);
    const dust = new Set([FX_COLORS.lateriteDust]);

    expect(thrown(own)).toEqual({ look: 'pkMound', burst: 'pkMoundBurst', dust });
    expect(thrown(0)).toMatchObject({ look: undefined, burst: 'eruption' });
    expect(thrown(0).dust).not.toEqual(dust);
  });
});

describe('a raider still waiting to ambush', () => {
  it('counts until it is in the fight: a shadow until its raider falls, a mound until it bursts', () => {
    const game = gameAt(190);
    game.projectiles.push(
      { kind: 'dropMark', raider: null },
      { kind: 'dropMark', raider: {} },
      { kind: 'mound', eruptAt: 0 },
      { kind: 'mound', eruptAt: 40 },
      { kind: 'knife' },
    );
    expect(pendingAmbushes(game)).toBe(2);
  });
});
