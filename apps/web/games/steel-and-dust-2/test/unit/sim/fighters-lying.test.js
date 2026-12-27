import { describe, expect, it } from 'vitest';
import { LYING_REACH } from '../../../src/data/enemies/raider-reach.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { settleBodies } from '../../../src/sim/fighters/lying.js';

const OVERHANG = MISSIONS.findIndex((mission) => mission.bodyOverhang !== undefined);
const { bodyOverhang } = MISSIONS[OVERHANG];
const OTHER = MISSIONS.findIndex((mission) => mission.bodyOverhang === undefined);

// a road at 192, a step of 32 px at 168 with one of 16 px over it at 152, and a wall at 136 behind both
const LEDGES = [
  { until: 100, y: 192 },
  { until: 132, y: 168 },
  { until: 148, y: 152 },
  { until: 400, y: 136 },
];
const heights = Array.from({ length: 400 }, (_, x) => LEDGES.find(({ until }) => x < until).y);

const level = Array(400).fill(192);
const overWater = (deck) => ({
  heights: Array(400).fill(320),
  platforms: [deck],
  water: [{ from: 0, to: 400, level: 178, lake: true }],
});

function lyingAt(x, terrain, body = {}) {
  const { heights: ground, platforms } = terrain;
  const y = platforms[0]?.y ?? ground[x];

  return { x, y, facing: -1, state: 'ko', side: 'enemy', airborne: false, stateTime: 20, ...body };
}

function settle(fighters, terrain, ticks = 80) {
  const game = {
    missionIndex: OVERHANG,
    terrain,
    fighters,
    particles: [],
    stage: { zoneIndex: 0 },
  };
  for (let tick = 0; tick < ticks; tick++) {
    settleBodies(game);
  }

  return game;
}

// where one beaten at `x` comes to lie; he falls at once here, as his fall is no part of this
function comesToLieAt(x, missionIndex = OVERHANG) {
  const terrain = { heights, platforms: [] };
  const body = lyingAt(x, terrain);
  for (let tick = 0; tick < 80; tick++) {
    settleBodies({ missionIndex, terrain, fighters: [body] });
    if (body.airborne) {
      Object.assign(body, { airborne: false, y: heights[Math.floor(body.x)] });
    }
  }

  return { x: Math.floor(body.x), y: body.y };
}

describe('a beaten raider', () => {
  it('lies still where the ground holds all of him', () => {
    expect(comesToLieAt(60)).toEqual({ x: 60, y: 192 });
  });

  it('rolls off a ledge shorter than he is to the next that has room', () => {
    expect(comesToLieAt(140)).toEqual({ x: 116, y: 168 });
  });

  it('does not lie with his head in a wall', () => {
    expect(comesToLieAt(131).x).toBeLessThan(120);
  });

  it('slides back from the edge of a drop', () => {
    expect(comesToLieAt(152).x).toBeGreaterThan(159);
  });

  it('lies where he fell on every other road', () => {
    expect(comesToLieAt(140, OTHER)).toEqual({ x: 140, y: 152 });
  });

  it('is held by the floor along all of his own picture, whichever way he lies', () => {
    const cart = overWater({ x: 100, y: 106, width: 76 });
    const [behind, before] = LYING_REACH.vineman;
    for (const [x, facing] of [
      [104, 1],
      [172, 1],
      [104, -1],
      [172, -1],
    ]) {
      const runner = lyingAt(x, cart, { facing, def: { sprite: 'vineman' } });
      settle([runner], cart);
      const [left, right] = facing > 0 ? [behind, before] : [before, behind];

      expect(runner.x - left).toBeGreaterThanOrEqual(100 - bodyOverhang);
      expect(runner.x + right).toBeLessThanOrEqual(176 + bodyOverhang);
    }
  });

  it('does not lie on another who fell there first', () => {
    const terrain = { heights: level, platforms: [] };
    const [first, second] = [lyingAt(200, terrain, { stateTime: 40 }), lyingAt(204, terrain)];
    settle([first, second], terrain, 20);

    expect(first.x).toBe(200);
    expect(second.x - first.x).toBeGreaterThanOrEqual(16);
  });

  it('goes up in a puff and is gone where no floor near is as long as he', () => {
    const post = overWater({ x: 190, y: 106, width: 16 });
    const runner = lyingAt(198, post, { def: { sprite: 'vineman' } });
    const game = settle([runner], post, 1);

    expect(runner).toMatchObject({ airborne: true, endsAloft: true });
    runner.vy = 0;
    settleBodies(game);
    expect(runner.removed).toBe(true);
    expect(game.particles.length).toBeGreaterThan(4);
  });

  it('finds his feet there, if he is not beaten yet', () => {
    const post = overWater({ x: 190, y: 106, width: 16 });
    const runner = lyingAt(198, post, { state: 'down', def: { sprite: 'vineman' } });
    settle([runner], post, 1);

    expect(runner).toMatchObject({ state: 'hurt', x: 198, y: 106 });
  });
});
