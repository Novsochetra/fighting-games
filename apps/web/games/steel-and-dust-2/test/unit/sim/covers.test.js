import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { HIDE } from '../../../src/data/ambush.js';
import { GRAVITY } from '../../../src/sim/fighters/physics.js';
import {
  coverBox,
  coverTaken,
  createCovers,
  hideBehind,
  hidersWaiting,
  startleTells,
  strikeCoversIn,
  updateCovers,
} from '../../../src/sim/hazards/covers.js';
import { seededRandom } from '../../support/seeded-random.js';
import { createPlayingGame } from '../../support/test-game.js';

const originalRandom = Math.random;
const TELL = { sprite: 'tuft', period: 120, burst: 'leaves' };

function coverGame(heroX = 60) {
  const sounds = [];
  const game = createPlayingGame({ io: { sfx: (key) => sounds.push(key) } });

  game.arena = { left: 0, right: 384 * 3 };
  game.stage.waveIndex = 0;
  game.player.x = heroX;
  game.covers = createCovers([
    { x: 300, y: 184, halfWidth: 20, height: 40 },
    { x: 500, y: 184, halfWidth: 16, height: 36 },
  ]);

  return { game, sounds };
}

const raiders = (game) => game.fighters.filter((fighter) => fighter.side === 'enemy');

const run = (game, ticks) => {
  for (let i = 0; i < ticks; i++) {
    updateCovers(game);
  }
};

describe('a raider hiding behind a cover', () => {
  beforeEach(() => {
    Math.random = seededRandom(9);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('slips behind the cover nearest the place his wave names, one raider to a cover', () => {
    const { game } = coverGame();

    expect(hideBehind(game, { kind: 'assassin', cover: 310, tell: TELL })).toBe(true);
    expect(game.covers[0].hider).toEqual({
      kind: 'assassin',
      tell: TELL,
      time: 0,
      ready: 0,
      alone: 0,
    });
    expect(game.covers[0].claim).toEqual({ zone: 0, wave: 0 });
    expect(coverTaken(game, 300)).toBe(true);
    expect(coverTaken(game, 500)).toBe(false);
    expect(hideBehind(game, { kind: 'knife', cover: 300, tell: TELL })).toBe(false);
    expect(hidersWaiting(game)).toBe(1);
  });

  it('finds no cover on a road without any', () => {
    const { game } = coverGame();
    game.covers = [];

    expect(hideBehind(game, { kind: 'assassin', cover: 300, tell: TELL })).toBe(false);
  });

  it('waits unseen while the hero is far off', () => {
    const { game } = coverGame();
    hideBehind(game, { kind: 'assassin', cover: 300, tell: TELL });
    run(game, 60);

    expect(raiders(game)).toHaveLength(0);
    expect(game.covers[0].hider.time).toBe(60);
  });

  it('gathers himself once a hero comes within reach, and goes even if the hero backs off', () => {
    const { game } = coverGame(300 - HIDE.reach - 1);
    hideBehind(game, { kind: 'assassin', cover: 300, tell: TELL });
    run(game, 5);
    expect(game.covers[0].hider.ready).toBe(0);

    game.player.x = 300 - HIDE.reach;
    run(game, 1);
    game.player.x = 0;
    run(game, HIDE.ready - 2);
    expect(game.covers[0].hider.ready).toBe(HIDE.ready - 1);
    expect(raiders(game)).toHaveLength(0);
    run(game, 1);

    expect(raiders(game)).toHaveLength(1);
  });

  it("vaults out over the cover's top toward the hero, in a burst of leaves", () => {
    const { game, sounds } = coverGame();
    hideBehind(game, { kind: 'assassin', cover: 300, tell: TELL });
    game.player.x = 300 - HIDE.reach;
    run(game, HIDE.ready);

    const [raider] = raiders(game);
    const cover = game.covers[0];
    expect(raider).toMatchObject({
      kind: 'assassin',
      x: 300,
      y: cover.y,
      airborne: true,
      state: 'air',
    });
    expect(raider.vx).toBeCloseTo(-HIDE.leapVx);
    // he rises from his feet behind the cover as high over its top as a leap from the top goes
    const peak = (raider.vy * raider.vy) / (2 * GRAVITY);
    expect(peak - cover.height).toBeCloseTo((HIDE.leapVy * HIDE.leapVy) / (2 * GRAVITY));
    expect(raider.dropping).toBe(true);
    expect(game.covers[0]).toMatchObject({ hider: null, leaper: raider });
    expect(game.covers[0].flushed.tell).toBe(TELL);
    expect(game.particles.some((particle) => particle.kind === 'leaf')).toBe(true);
    expect(sounds).toContain('branchSnap');
    expect(hidersWaiting(game)).toBe(0);
  });

  it('throws up grit and dust for a tell that bursts grit', () => {
    const { game, sounds } = coverGame(290);
    hideBehind(game, { kind: 'assassin', cover: 300, tell: { ...TELL, burst: 'grit' } });
    run(game, HIDE.ready);

    expect(game.particles.some((particle) => particle.kind === 'leaf')).toBe(false);
    expect(sounds).toContain('perchLeap');
  });

  it('lands stabbing once he is down on the road', () => {
    const { game } = coverGame(290);
    hideBehind(game, { kind: 'assassin', cover: 300, tell: TELL });
    run(game, HIDE.ready);
    const [raider] = raiders(game);
    Object.assign(raider, { airborne: false, state: 'idle', y: 184 });
    run(game, 1);

    expect(raider).toMatchObject({ state: 'attack', move: { name: 'Drop Slam' } });
    expect(raider.dropping).toBe(false);
    expect(game.covers[0].leaper).toBe(null);
  });

  it('lands no stab if a blow caught him in the air', () => {
    const { game } = coverGame(290);
    hideBehind(game, { kind: 'assassin', cover: 300, tell: TELL });
    run(game, HIDE.ready);
    const [raider] = raiders(game);
    raider.state = 'juggle';
    run(game, 1);

    expect(raider.move).toBe(null);
    expect(game.covers[0].leaper).toBe(null);
  });

  it('is knocked out dazed by a blow on his cover, tumbling out toward the hero', () => {
    const { game, sounds } = coverGame(250);
    hideBehind(game, { kind: 'assassin', cover: 300, tell: TELL });
    strikeCoversIn(game, { x: 270, y: 150, width: 20, height: 10 });

    const [raider] = raiders(game);
    expect(raider).toMatchObject({ state: 'juggle', airborne: true, dropping: false });
    expect(raider.vx).toBeCloseTo(-HIDE.dazedVx);
    expect(game.covers[0].leaper).toBe(null);
    expect(sounds).toContain('blunt');
  });

  it('is not knocked out by a blow that misses his cover, nor out of an empty one', () => {
    const { game } = coverGame(250);
    hideBehind(game, { kind: 'assassin', cover: 300, tell: TELL });
    strikeCoversIn(game, { x: 200, y: 150, width: 20, height: 10 });
    strikeCoversIn(game, { x: 490, y: 160, width: 20, height: 10 });

    expect(raiders(game)).toHaveLength(0);
  });

  it('leaps out by himself once the rest of his wave is down, however far off the hero is', () => {
    const { game } = coverGame(0);
    hideBehind(game, { kind: 'assassin', cover: 500, tell: TELL });
    game.fighters.push({ side: 'enemy', state: 'idle' });
    run(game, HIDE.alone * 2);
    expect(raiders(game)).toHaveLength(1);

    game.fighters.pop();
    run(game, HIDE.alone - 1);
    expect(raiders(game)).toHaveLength(0);
    run(game, 1);

    expect(raiders(game)).toHaveLength(1);
  });

  it('waits for his own wave before he counts, or goes by himself', () => {
    const { game } = coverGame(0);
    hideBehind(game, { kind: 'assassin', cover: 500, tell: TELL });
    game.covers[0].claim = null;
    game.stage.waveIndex = 1;
    hideBehind(game, { kind: 'knife', cover: 300, tell: TELL });
    game.stage.waveIndex = 0;

    expect(hidersWaiting(game)).toBe(1);
    run(game, HIDE.alone * 2);
    expect(game.covers[0].hider.kind).toBe('knife');
  });
});

describe('the covers of a road', () => {
  it("hide each hiding wave's first raider behind his cover from the start", () => {
    const zones = [
      { waves: [{ kinds: ['knife'], ambush: null }] },
      {
        waves: [
          { kinds: ['scrapper'], ambush: null },
          { kinds: ['assassin', 'knife'], ambush: 'hide', cover: 505, tell: TELL },
        ],
      },
    ];
    const covers = createCovers(
      [
        { x: 300, y: 184, halfWidth: 20, height: 40 },
        { x: 500, y: 184, halfWidth: 16, height: 36, tuft: [4, 2] },
      ],
      zones,
    );

    expect(covers[0].hider).toBe(null);
    expect(covers[1]).toMatchObject({
      tuft: [4, 2],
      hider: { kind: 'assassin', tell: TELL },
      claim: { zone: 1, wave: 1 },
    });
  });
});

describe("a cover's box", () => {
  it('stands on its feet, as wide and tall as the cover', () => {
    expect(coverBox({ x: 300, y: 184, halfWidth: 20, height: 40 })).toEqual({
      x: 280,
      y: 144,
      width: 40,
      height: 40,
    });
  });
});

describe('a tell that takes fright', () => {
  beforeEach(() => {
    Math.random = seededRandom(9);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('flies off the moment the raider gathers himself, before he leaps, and only once', () => {
    const bird = { ...TELL, sprite: 'bird', flush: 'bird-off', flees: true };
    const { game } = coverGame(300 - HIDE.reach + 4);
    hideBehind(game, { kind: 'assassin', cover: 300, tell: bird });
    game.tickCount = 50;

    run(game, 1);
    const fled = game.covers[0].flushed;

    expect(fled).toEqual({ tell: bird, tick: 50 });
    expect(game.covers[0].hider).not.toBeNull();
    expect(raiders(game)).toHaveLength(0);

    run(game, HIDE.ready);

    expect(raiders(game)).toHaveLength(1);
    expect(game.covers[0].flushed).toBe(fled);
  });

  it('is off at once from under something great coming down, and not from beside it', () => {
    const bird = { ...TELL, sprite: 'bird', flush: 'bird-off', flees: true };
    const { game } = coverGame(20);
    hideBehind(game, { kind: 'assassin', cover: 300, tell: bird });
    game.tickCount = 50;

    startleTells(game, { from: 320, to: 460 });
    expect(game.covers[0].flushed).toBeNull();

    startleTells(game, { from: 200, to: 340 });
    expect(game.covers[0].flushed).toEqual({ tell: bird, tick: 50 });
    expect(game.covers[0].hider.fled).toBe(true);
  });
});
