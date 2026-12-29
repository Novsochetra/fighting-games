import { afterEach, describe, expect, it } from 'vitest';
import { BAT_STREAM } from '../../../src/data/bat-stream.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { heroesOf } from '../../../src/sim/coop/heroes.js';
import { callBatStream } from '../../../src/sim/hazards/bat-stream.js';
import { leaveSmoke } from '../../../src/sim/hazards/smoke-clouds.js';
import { tick } from '../../../src/sim/tick.js';
import { putOnBatRoad, standAt } from '../../support/bat-road.js';
import { createCoopGame, pressFor, releaseFor } from '../../support/coop-game.js';
import { spawnEnemy } from '../../support/loot-game.js';
import { seededRandom } from '../../support/seeded-random.js';

const MISSION_COUNT = MISSIONS.length;
const CROSSING = BAT_STREAM.warn + BAT_STREAM.pushRise + 4;

// two heroes and three raiders on the high bank, their screen locked, and a flurry on its way
function fightInTheStream({ raiders = ['knife', 'grunt', 'shield'], lasts = 220 } = {}) {
  const game = createCoopGame();
  const { left } = putOnBatRoad(game, { batStream: {} });
  const [player, partner] = heroesOf(game);
  game.fighters = [player, partner];
  standAt(game, player, left + 700);
  standAt(game, partner, left + 860);
  const band = raiders.map((kind, i) => {
    const raider = spawnEnemy(game, kind, left + 900 + i * 30);

    return standAt(game, raider, raider.x);
  });
  Object.assign(game, { arena: { left: left + 580, right: left + 964 }, banner: null });
  Object.assign(game.stage, { waveIndex: 0, waveDelay: 0 });
  game.camera.x = left + 580;
  callBatStream(game, { lasts });

  return { game, left, player, partner, band };
}

function run(game, ticks, each = () => {}) {
  for (let i = 0; i < ticks; i++) {
    heroesOf(game).forEach((hero) => Object.assign(hero, { hp: hero.maxHp, invincible: 0 }));
    tick(game);
    each(i);
  }
}

// the farthest left and the lowest anyone was
function widestOf(game, seen) {
  for (const { x, y } of game.fighters) {
    seen.left = Math.min(seen.left, x);
    seen.lowest = Math.max(seen.lowest, y);
  }
}

function withSeed(seed, play) {
  const original = Math.random;
  Math.random = seededRandom(seed);
  try {
    return play();
  } finally {
    Math.random = original;
  }
}

const shots = (game) =>
  JSON.stringify([
    game.fighters.map(({ kind, x, y, hp, state }) => [kind, x, y, hp, state]),
    game.fires.map(({ bows }) => bows),
    game.batStream.phase,
  ]);

afterEach(() => {
  MISSIONS.length = MISSION_COUNT;
});

describe('a fight in the bat stream', () => {
  it('pushes the hero in the open and leaves the one by the torch where he stands', () => {
    const { game, player, partner } = fightInTheStream({ raiders: [] });
    const raider = spawnEnemy(game, 'grunt', 0);
    const [from, by] = [player.x, partner.x];

    run(game, CROSSING + 60, () => standAt(game, raider, player.x + 250));
    expect(player.x).toBeLessThan(from - 25);
    expect(partner.x).toBe(by);
  });

  it('can be walked against', () => {
    const { game, player, left } = fightInTheStream({ raiders: [] });
    game.fighters.push(standAt(game, spawnEnemy(game, 'grunt', 0), left + 950));
    run(game, CROSSING);
    const from = player.x;

    pressFor(game.input, 'right');
    run(game, 40);
    releaseFor(game.input, 'right');
    expect(player.x).toBeGreaterThan(from + 25);
  });

  it('keeps everyone on the road, inside the screen, and hurts nobody by itself', () => {
    const { game, left, band } = fightInTheStream();
    const hp = band.map((raider) => raider.hp);
    const seen = { left: Infinity, lowest: 0 };

    withSeed(4, () => run(game, 420, () => widestOf(game, seen)));
    expect(seen.left).toBeGreaterThanOrEqual(left + 560);
    expect(seen.lowest).toBeLessThanOrEqual(184);
    expect(band.map((raider) => raider.hp)).toEqual(hp);
    expect(game.batStream.phase).toBe('calm');
  });

  it('runs the same way every time', () => {
    const play = () =>
      withSeed(11, () => {
        const { game } = fightInTheStream();
        leaveSmoke(game, { x: game.player.x, y: game.player.y });
        run(game, 300);
        MISSIONS.length = MISSION_COUNT;

        return shots(game);
      });

    expect(play()).toBe(play());
  });
});
