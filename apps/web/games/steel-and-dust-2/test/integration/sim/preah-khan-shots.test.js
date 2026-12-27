import { describe, expect, it } from 'vitest';
import { FX_SPRITES } from '../../../src/data/fx-sprites.js';
import { POOL_LEVEL } from '../../../src/data/missions/moats.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { shotSurface } from '../../../src/render/fx/shot-surface.js';
import { lobBoulder } from '../../../src/sim/hazards/boulders.js';
import { fireEnemyShot } from '../../../src/sim/hazards/enemy-shots.js';
import { missionOf } from '../../../src/sim/stage/mission.js';
import { openZone, zoneOf } from '../../support/preah-khan-route.js';
import { createPlayingGame, runTicks } from '../../support/test-game.js';

const FLIES_FOR = 160;
// a stretch of the galleries where the road is under their water, one of their dry floor, and one of the road that is dry
const POOL = 5336;
const HALL = 5484;
const DRY = 520;

const themesWith = (look) => MISSIONS.filter((one) => one[look]).map(({ theme }) => theme);

// the hero stands on the spot, and a stone is thrown at him from beside it
function throwAt(game, x) {
  Object.assign(game.player, { x, invincible: FLIES_FOR * 2 });
  game.camera.x = x - 192;
  const thrower = { ...game.player, x: x - 60, y: game.player.y, facing: 1, side: 'enemy' };
  lobBoulder(game, thrower);

  return game.projectiles[game.projectiles.length - 1];
}

function summonsOf(game, x) {
  const rock = throwAt(game, x);
  Object.assign(rock, { x, speed: 0, hitTargets: new Set() });
  game.fighters = game.fighters.filter((fighter) => fighter !== game.player);
  const seen = new Set();
  for (let i = 0; i < FLIES_FOR; i++) {
    runTicks(game, 1);
    game.summons.forEach((summon) => seen.add(summon));
  }

  return [...seen];
}

const burstsOf = (game, x) => summonsOf(game, x).map(({ look, sprite }) => look ?? sprite);
const planesOf = (game, x) =>
  summonsOf(game, x)
    .filter(({ sprite }) => /shards$/i.test(sprite))
    .map(({ behind }) => behind);

describe("a stone thrown on Preah Khan's road", () => {
  it('wears the look of this road, and on every other the old one', () => {
    expect(throwAt(openZone(zoneOf('road')).game, DRY).look).toBe('pk');
    expect(throwAt(createPlayingGame(), 400).look).toBeNull();
    expect(themesWith('rockLook')).toEqual(['preahKhan']);
  });

  it('flies to pieces on dry ground, and throws up water in a pool', () => {
    expect(burstsOf(openZone(zoneOf('road')).game, DRY)).toContain('pkShards');
    expect(burstsOf(openZone(zoneOf('gallery')).game, POOL)).toContain('pkPlopBrown');
  });

  // Bug: in the brown halls the stone's dust was as grey-green as on the road outside.
  it("throws up the galleries' own brown dust there, frame for frame the same burst", () => {
    expect(burstsOf(openZone(zoneOf('gallery')).game, HALL)).toContain('pkShardsBrown');
    expect(FX_SPRITES.pkShardsBrown).toEqual(FX_SPRITES.pkShards);
  });

  // Bug: the largest piece flew over the hero's chest and face while he was hit.
  it('flies to pieces behind the fighters there, and on every other road before them', () => {
    expect(planesOf(openZone(zoneOf('road')).game, DRY)).toEqual([true]);
    expect(planesOf(openZone(zoneOf('gallery')).game, HALL)).toEqual([true]);
    expect(planesOf(createPlayingGame(), 400)).toEqual([false]);
  });

  it('is marked on the water, not on the bed under it', () => {
    const { game } = openZone(zoneOf('gallery'));

    expect(shotSurface(game.terrain, missionOf(game))(POOL, 0)).toBe(POOL_LEVEL);
  });
});

describe("a fire pot thrown on Preah Khan's road", () => {
  const thrownIn = (game) => {
    const bomber = { ...game.player, facing: 1, scale: 1, side: 'enemy' };
    fireEnemyShot(game, bomber, 'bomb');

    return game.projectiles.at(-1);
  };

  it('wears the look of the five newest roads, and on every other the old one', () => {
    const newest = ['phnomDa', 'samborPreiKuk', 'bengMealea', 'neakPean', 'preahKhan'];
    expect(themesWith('shotLook')).toEqual(newest);
    expect(thrownIn(openZone(zoneOf('gallery')).game).look).toBe('pk');
    expect(thrownIn(createPlayingGame())).not.toHaveProperty('look');
  });
});
