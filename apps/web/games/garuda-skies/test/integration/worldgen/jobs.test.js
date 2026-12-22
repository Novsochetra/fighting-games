import { describe, expect, it, vi } from 'vitest';
import { COARSE_GRID, GRID } from '../../../src/config.js';
import { buildWorld } from '../../../src/worldgen/build-world.js';
import { runJob } from '../../../src/worldgen/jobs.js';
import { RECIPES } from '../../../src/worldgen/recipes/index.js';

const asked = vi.hoisted(() => []);
const reached = vi.hoisted(() => (name) => (input) => ({ name, input }));

vi.mock('../../../src/worldgen/clouds.js', () => ({ clouds: reached('clouds') }));
vi.mock('../../../src/worldgen/erosion.js', () => ({ erode: reached('erode') }));
vi.mock('../../../src/worldgen/forest.js', () => ({ forest: reached('forest') }));
vi.mock('../../../src/worldgen/grain.js', () => ({ grain: reached('grain') }));
vi.mock('../../../src/worldgen/levels.js', () => ({
  heights: reached('heights'),
  peaks: reached('peaks'),
}));
vi.mock('../../../src/worldgen/outline.js', () => ({ outline: reached('outline') }));
vi.mock('../../../src/worldgen/paint.js', () => ({ paint: reached('paint') }));
vi.mock('../../../src/worldgen/palette-match.js', () => ({
  paletteMatch: reached('paletteMatch'),
}));
vi.mock('../../../src/worldgen/panorama.js', () => ({ panorama: reached('panorama') }));
vi.mock('../../../src/worldgen/relief.js', () => ({ relief: reached('relief') }));
vi.mock('../../../src/worldgen/scatter.js', () => ({ scatter: reached('scatter') }));
vi.mock('../../../src/worldgen/shadow.js', () => ({
  light: reached('light'),
  openness: reached('openness'),
}));
vi.mock('../../../src/worldgen/shore.js', () => ({ shore: reached('shore') }));

// The sheets are a few cells long: build-world only cuts, joins and passes them on.
vi.mock('../../../src/worldgen/pool.js', () => ({
  createPool: async ({ world, onDone }) => ({
    size: 2,
    stop: () => {},

    run: async (name, input = {}) => {
      asked.push({ name, input: { world, ...input } });
      onDone(name);
      const sheet = () => new Float32Array(4);

      return Object.fromEntries(
        ['land', 'ground', 'shoreline', 'crown', 'kinds', 'pixels', 'sunlit', 'open'].map((key) => [
          key,
          sheet(),
        ]),
      );
    },
  }),
}));

const rowsAsked = (name) =>
  asked
    .filter((job) => job.name === name)
    .reduce((rows, { input }) => rows + input.upto - input.from, 0);

describe('the jobs a world is built by', () => {
  it('knows every job the building asks for, and gives it the world’s recipe', async () => {
    const progress = [];
    await buildWorld({ world: 'frozen', colors: [], report: (share) => progress.push(share) });
    const names = [...new Set(asked.map(({ name }) => name))];

    expect(names).toHaveLength(15);
    for (const { name, input } of asked) {
      const done = runJob(name, input);

      expect(done.name).toBe(name);
      expect(done.input.recipe).toBe(RECIPES.frozen);
      expect(done.input).not.toHaveProperty('world');
    }

    expect(progress.at(-1)).toBeCloseTo(1, 6);
    expect(rowsAsked('outline')).toBe(COARSE_GRID);
    for (const name of ['relief', 'forest', 'paint']) {
      expect(rowsAsked(name)).toBe(GRID);
    }
  });

  it('answers a ping, by which the pool tries its workers', () => {
    expect(runJob('ping', {})).toEqual({});
  });
});
