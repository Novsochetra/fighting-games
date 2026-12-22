import { COARSE_GRID, GRID } from '../config.js';
import { createPool } from './pool.js';
import { runStrips, sliceAll } from './strips.js';

const EFFORT = {
  outline: 3,
  erode: 12,
  relief: 12,
  shore: 6,
  forest: 6,
  scatter: 2,
  light: 5,
  openness: 5,
  peaks: 3,
  heights: 3,
  paint: 14,
  clouds: 6,
  panorama: 2,
  grain: 2,
  paletteMatch: 4,
};
const STRIPED = new Set(['outline', 'relief', 'forest', 'paint']);
const TOTAL = Object.values(EFFORT).reduce((sum, value) => sum + value, 0);

async function buildGround(pool) {
  const drawn = await runStrips(pool, 'outline', COARSE_GRID, () => ({}));
  const { land } = await pool.run('erode', drawn);
  const rough = await runStrips(pool, 'relief', GRID, () => ({ land }));
  const { ground, shoreline } = await pool.run('shore', rough);
  const { crown, kinds } = await runStrips(pool, 'forest', GRID, (strip) => ({
    margin: 20,
    ...sliceAll({ ground, shoreline }, strip, 20),
  }));
  const surface = ground.map((height, index) => Math.max(height, 0) + crown[index]);

  return { ground, shoreline, crown, kinds, surface };
}

async function buildLand(pool) {
  const { ground, shoreline, crown, kinds, surface } = await buildGround(pool);
  const { props, solid } = await pool.run('scatter', { ground, shoreline, surface });

  const [{ sunlit }, { open }, peaks, heights] = await Promise.all([
    pool.run('light', { surface: solid }),
    pool.run('openness', { surface }),
    pool.run('peaks', { surface }),
    pool.run('heights', { surface, ground, shoreline }),
  ]);
  const { pixels } = await runStrips(pool, 'paint', GRID, (strip) => ({
    margin: 1,
    ...sliceAll({ surface, ground }, strip, 1),
    ...sliceAll({ shoreline, crown, kinds, sunlit, open }, strip, 0),
  }));

  return { solid, shoreline, pixels, props, peaks: peaks.levels, heights: heights.levels };
}

function progressOf(report) {
  const progress = { done: 0, size: 1 };

  const onDone = (name) => {
    progress.done += (EFFORT[name] ?? 0) / (STRIPED.has(name) ? progress.size : 1);
    report(Math.min(1, progress.done / TOTAL));
  };

  return { progress, onDone };
}

export async function buildWorld({ world, colors, report = () => {} }) {
  const { progress, onDone } = progressOf(report);
  const pool = await createPool({ world, onDone });
  progress.size = pool.size;

  try {
    const [land, clouds, panorama, grain, match] = await Promise.all([
      buildLand(pool),
      pool.run('clouds'),
      pool.run('panorama'),
      pool.run('grain'),
      pool.run('paletteMatch', { colors }),
    ]);

    return { id: world, land, clouds, panorama, grain, match };
  } finally {
    pool.stop();
  }
}
