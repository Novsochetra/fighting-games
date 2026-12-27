import { afterEach, describe, expect, it } from 'vitest';
import { STANDING_REACH } from '../../../../src/data/enemies/raider-reach.js';
import { MISSIONS } from '../../../../src/data/missions/index.js';
import { stepIn, stopsAtBrink } from '../../../../src/sim/brains/enemy/brink.js';
import { thinkEnemy } from '../../../../src/sim/brains/enemy/think-enemy.js';
import { createFighter } from '../../../../src/sim/fighters/create-fighter.js';
import { updateFighter } from '../../../../src/sim/fighters/update-fighter.js';
import { spawnRaiderAt } from '../../../../src/sim/stage/spawn-enemy.js';
import { createPlayingGame } from '../../../support/test-game.js';
import { seededRandom } from '../../../support/seeded-random.js';

const ROAD = MISSIONS.findIndex(({ keepsWithin }) => keepsWithin !== undefined);
const OTHER = MISSIONS.findIndex(({ keepsWithin }) => keepsWithin === undefined);
const { keepsWithin } = MISSIONS[ROAD];
const HIGH = 120;
const LOW = 176;
const A_TOE = 3;
const { random } = Math;

// a terrace from 200 to 400, a drop to the road on its left and a wall on its right
const heights = [...Array(200).fill(LOW), ...Array(200).fill(HIGH), ...Array(500).fill(40)];

function onTheTerrace(kind, { x, hero, missionIndex = ROAD }) {
  Math.random = seededRandom(3);
  const game = createPlayingGame();
  Object.assign(game, { missionIndex, gateRun: null, terrain: { heights, platforms: [] } });
  Object.assign(game, { covers: [], arena: { left: 0, right: 600 }, fighters: [game.player] });
  game.camera.x = 60;
  Object.assign(game.player, { x: hero, y: heights[hero] });
  const raider = spawnRaiderAt(game, kind, { x, y: heights[x] });
  Object.assign(raider.ai, { spacing: 60, cooldown: 9999 });

  return { game, raider };
}

// now and then he takes to another distance from the hero, which is no part of this
function live(game, raider, ticks) {
  const places = [];
  const { spacing } = raider.ai;
  for (let i = 0; i < ticks; i++) {
    raider.ai.spacing = spacing;
    updateFighter(game, raider);
    places.push({ x: raider.x, state: raider.state });
  }

  return places;
}

const reachOf = (kind) => STANDING_REACH[createFighter('enemy', kind, 0, 0).def.sprite];

describe('a raider at the brink of a drop', () => {
  afterEach(() => {
    Math.random = random;
  });

  it.each(['shield', 'runner'])('stands with all of him on the floor: %s', (kind) => {
    const { game, raider } = onTheTerrace(kind, { x: 240, hero: 143 });
    live(game, raider, 200);
    const [, before] = reachOf(kind);

    expect(raider.y).toBe(HIGH);
    expect(raider.x - before).toBeGreaterThan(200 - A_TOE);
    expect(raider.x - before).toBeLessThan(206);
  });

  it('goes back until all of him is over it again, and then stands still', () => {
    const { game, raider } = onTheTerrace('shield', { x: 202, hero: 143 });
    const places = live(game, raider, 90);
    const [, before] = reachOf('shield');

    expect(places.at(-1).x - before + keepsWithin).toBeGreaterThan(199.9);
    expect(new Set(places.slice(-30).map(({ x }) => x)).size).toBe(1);
    expect(new Set(places.slice(-30).map(({ state }) => state))).toEqual(new Set(['idle']));
  });

  it('puts no foot in the face of a wall', () => {
    const { game, raider } = onTheTerrace('shield', { x: 380, hero: 500 });
    game.player.y = 40;
    live(game, raider, 120);

    expect(raider.x + reachOf('shield')[1] - keepsWithin).toBeLessThanOrEqual(400);
  });

  it('goes over it all the same after a hero far beyond it', () => {
    const { game, raider } = onTheTerrace('shield', { x: 240, hero: 70 });
    raider.ai.spacing = 40;
    live(game, raider, 260);

    expect(raider.x).toBeLessThan(200);
    expect(raider.y).toBe(LOW);
  });

  // barred by another one tick and free to go the next, he trod to and fro with a foot in the air
  it('stays in for a while once he has stepped back from it', () => {
    const { game, raider } = onTheTerrace('shield', { x: 206, hero: 100 });
    Object.assign(raider, { state: 'idle' });
    stepIn(game, raider);
    expect(raider.walkDirection).toBe(-1);
    expect(stopsAtBrink(game, raider, 60)).toBe(true);

    for (let i = 0; i < 60; i++) {
      Object.assign(raider, { x: 240, state: 'idle' });
      stepIn(game, raider);
    }

    raider.x = 206;
    expect(stopsAtBrink(game, raider, 60)).toBe(false);
  });

  it('stands at its very edge on every other road', () => {
    const { game, raider } = onTheTerrace('shield', {
      ...{ x: 202, hero: 143, missionIndex: OTHER },
    });
    Object.assign(raider, { state: 'idle', vx: 0 });
    raider.ai.spacing = 59;
    thinkEnemy(game, raider);

    expect(raider.state).toBe('idle');
  });

  it('goes down to a hero close under it once it is his turn to strike, and waits up there till then', () => {
    const goesDown = (hasToken) => {
      const { game, raider } = onTheTerrace('shield', { x: 214, hero: 176 });
      Object.assign(raider, { hasToken });
      live(game, raider, 120);

      return raider.y === LOW;
    };

    expect(goesDown(true)).toBe(true);
    expect(goesDown(false)).toBe(false);
  });

  it('goes down to a hero too far under him to shoot at, once it is his turn', () => {
    const waits = (missionIndex) => {
      const { game, raider } = onTheTerrace('sentry', { x: 262, hero: 122, missionIndex });
      Object.assign(raider, { hasToken: true });
      raider.ai.cooldown = 0;
      live(game, raider, 220);

      return raider.y === HIGH;
    };

    expect(waits(ROAD)).toBe(false);
    expect(waits(OTHER)).toBe(true);
  });
});
