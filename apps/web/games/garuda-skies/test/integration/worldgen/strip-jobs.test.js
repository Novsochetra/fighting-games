import { describe, expect, it, vi } from 'vitest';
import { COARSE_GRID, GRID } from '../../../src/config.js';
import { runJob } from '../../../src/worldgen/jobs.js';
import { RECIPES } from '../../../src/worldgen/recipes/index.js';

// Seconds of work on whole maps, and far more on a busy machine.
vi.setConfig({ testTimeout: 60000, hookTimeout: 60000 });

const STRIP = { from: 700, upto: 702 };
const ROWS = STRIP.upto - STRIP.from;

const land = new Float32Array(COARSE_GRID * COARSE_GRID).fill(60);

const sheet = (rows, Sheet = Float32Array) => new Sheet(rows * GRID);

describe.each(Object.keys(RECIPES))('a strip of %s built by name', (world) => {
  const run = (name, input) => runJob(name, { world, ...STRIP, ...input });

  it('draws its rough shape and stretches it over the full grid', () => {
    const drawn = run('outline').land;
    const { ground } = run('relief', { land });

    expect(drawn).toHaveLength(ROWS * COARSE_GRID);
    expect(drawn.every(Number.isFinite)).toBe(true);
    expect(ground).toHaveLength(ROWS * GRID);
    expect(ground.every(Number.isFinite)).toBe(true);
  });

  it('plants its forest and paints it', () => {
    const margin = 20;
    const ground = sheet(ROWS + margin * 2).fill(30);
    const shoreline = sheet(ROWS + margin * 2).fill(200);
    const { crown, kinds } = run('forest', { margin, ground, shoreline });
    const { pixels } = run('paint', {
      margin: 1,
      surface: sheet(ROWS + 2).fill(30),
      ground: sheet(ROWS + 2).fill(30),
      shoreline: sheet(ROWS).fill(200),
      crown,
      kinds,
      sunlit: sheet(ROWS, Uint8Array).fill(255),
      open: sheet(ROWS, Uint8Array).fill(180),
    });

    expect(crown.every((height) => height >= 0 && height < 60)).toBe(true);
    expect(pixels).toHaveLength(ROWS * GRID * 4);
    expect(pixels.some((value) => value > 0)).toBe(true);
  });
});
