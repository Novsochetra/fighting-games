import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { screenEdges } from '../../../src/sim/fighters/arena-bounds.js';
import { spawnEnemy } from '../../../src/sim/stage/spawn-enemy.js';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import { windState } from '../../../src/sim/stage/wind.js';
import { standOn } from '../../support/krut-arena.js';
import { seededRandom } from '../../support/seeded-random.js';
import { createPlayingGame, runTicks } from '../../support/test-game.js';

const originalRandom = Math.random;
const mission = MISSIONS.findIndex(({ theme }) => theme === 'preahKhan');
const { zones } = MISSIONS[mission];
const court = zones.at(-1);
const [, drums] = court.perches;

// Krut let into a zone, and all that is seen of him tick by tick until he has looked the hero over
function arrival(place) {
  const game = createPlayingGame();
  standOn(game, place);
  game.player.x = place.left + 120;
  game.player.y = groundAt(game.terrain, game.player.x);
  spawnEnemy(game, 'krut', 1);

  const seen = [];
  for (let i = 0; i < 400 && (i < 2 || game.boss.move); i++) {
    runTicks(game, 1);
    const { x, y, move } = game.boss;
    seen.push({ x, y, move: move?.id, wind: windState(game).phase, tongue: game.stormTongue });
  }

  return { game, seen };
}

const onCourt = () => arrival({ mission, zone: zones.length - 1, left: court.left });

describe('how Krut comes', () => {
  beforeEach(() => {
    Math.random = seededRandom(5);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('is off the screen while the tongue of dust leans in and his eyes light in it', () => {
    const { game, seen } = onCourt();
    const { right } = screenEdges(game);
    const hidden = seen.filter(({ move }) => move === 'krutArrive');

    expect(hidden.length).toBeGreaterThan(50);
    expect(hidden.every(({ x, tongue }) => x > right + 60 && tongue)).toBe(true);
  });

  it('is there with the beat that tears it, and drops onto the drums', () => {
    const { seen } = onCourt();
    const moves = [...new Set(seen.map(({ move }) => move))];
    expect(moves).toEqual([
      ...['krutArrive', 'krutTear', 'krutDrop', 'krutAlight', 'krutBehold', undefined],
    ]);

    const [landed] = seen.filter(({ move }) => move === 'krutAlight');
    expect([landed.x, landed.y]).toEqual([drums.x, drums.y]);
  });

  it('lays the grass flat with that beat, and moves no hero by it', () => {
    const { game, seen } = onCourt();
    const blown = seen.filter(({ wind }) => wind === 'gusting');

    expect(blown[0].move).toBe('krutTear');
    expect(blown.at(-1).move).toBe('krutBehold');
    expect(Math.abs(game.player.x - court.left - 120)).toBeLessThan(3);
  });

  it('flies in over the side on a road that has no storm of his', () => {
    const { game, seen } = arrival({ mission: 0, zone: 0, left: 0 });

    expect(seen.some(({ tongue }) => tongue)).toBe(false);
    expect(seen.at(-1).x).toBeLessThan(screenEdges(game).right);
  });
});
