import { describe, expect, it, vi } from 'vitest';
import { createWorld } from '../../../src/sim/create-world.js';
import { step } from '../../../src/sim/step.js';

function testMap(items = []) {
  const floor = [1, 1, 1, 1, 0, 0, 1, 1, 1, 1];
  const wall = [0, 0, 0, 0, 0, 0, 0, 0, 0, 2];

  return {
    format: 'arcade-map',
    version: 1,
    kit: 'map-sandbox',
    name: 'Test',
    properties: { start: 24 },
    layers: [
      {
        id: 'ground',
        type: 'tiles',
        tileSize: 16,
        columns: 10,
        rows: 4,
        data: [...Array(10).fill(0), ...wall, ...wall, ...floor],
      },
      { id: 'props', type: 'objects', items },
    ],
  };
}

const IDLE = { left: false, right: false, jump: false };

function run(world, input, ticks) {
  for (let i = 0; i < ticks; i++) {
    step(world, input);
  }
}

describe('the hero on a map of tiles', () => {
  it('stands on the floor it starts over', () => {
    const world = createWorld(testMap());
    run(world, IDLE, 30);

    expect(world.hero).toMatchObject({ x: 24, y: 48, onGround: true });
  });

  it('jumps off the floor and lands on it again', () => {
    const world = createWorld(testMap());
    run(world, IDLE, 5);
    step(world, { ...IDLE, jump: true });
    run(world, IDLE, 5);

    expect(world.hero.y).toBeLessThan(40);

    run(world, IDLE, 60);

    expect(world.hero).toMatchObject({ y: 48, onGround: true });
  });

  it('stops at a wall', () => {
    const world = createWorld(testMap(), { startX: 120 });
    run(world, { ...IDLE, right: true }, 120);

    expect(world.hero.x).toBe(144 - 5);
  });

  it('marks a fall into a pit and starts the hero again', () => {
    const markDeath = vi.fn();
    const world = createWorld(testMap(), { index: 2, startX: 72, io: { markDeath } });
    run(world, IDLE, 60);

    expect(markDeath).toHaveBeenCalledWith({ map: 2, x: 72, y: 64 });
    expect(world.deaths).toBeGreaterThan(0);
  });

  it('takes the coins it touches and stops at the flag', () => {
    const items = [
      { kind: 'coin', x: 40, y: 40 },
      { kind: 'coin', x: 40, y: 0 },
      { kind: 'flag', x: 56 },
    ];
    const world = createWorld(testMap(items));
    run(world, { ...IDLE, right: true }, 60);

    expect(world.coins.map((coin) => coin.taken)).toEqual([true, false]);
    expect(world.cleared).toBe(true);
    expect(world.hero.x).toBeLessThan(64);
  });
});
