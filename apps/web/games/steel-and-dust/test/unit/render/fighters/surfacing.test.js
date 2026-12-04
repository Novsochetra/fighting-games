import { describe, expect, it } from 'vitest';
import { drawSurfacing, surfacingDrop } from '../../../../src/render/fighters/surfacing.js';
import { SURFACE_TICKS } from '../../../../src/sim/stage/surfacing.js';

function recordingPainter() {
  const calls = [];
  const record =
    (name) =>
    (...args) =>
      calls.push([name, ...args]);
  const context = {};
  for (const name of ['save', 'beginPath', 'rect', 'clip', 'translate', 'restore']) {
    context[name] = record(name);
  }

  return { painter: { context }, calls, draw: record('draw') };
}

describe('a boss coming up out of the water', () => {
  it('is drawn as he is once he is up', () => {
    const { painter, calls, draw } = recordingPainter();

    drawSurfacing(painter, { x: 100, y: 184, surfacing: 0 }, draw);

    expect(calls).toEqual([['draw']]);
  });

  it('is drawn deepest as he starts, and higher every tick until he is up', () => {
    const drops = [SURFACE_TICKS, SURFACE_TICKS / 2, 1].map((surfacing) =>
      surfacingDrop({ surfacing }),
    );

    expect(drops[0]).toBeGreaterThan(drops[1]);
    expect(drops[1]).toBeGreaterThan(drops[2]);
    expect(surfacingDrop({ surfacing: 0 })).toBe(0);
  });

  it('is drawn lower by how far he has still to rise, cut off at the water line', () => {
    const { painter, calls, draw } = recordingPainter();
    const boss = { x: 100, y: 184, surfacing: SURFACE_TICKS };

    drawSurfacing(painter, boss, draw);

    const [, left, top, width, height] = calls.find(([name]) => name === 'rect');
    expect(left < boss.x && boss.x < left + width).toBe(true);
    expect(top + height).toBe(boss.y + 11);
    expect(calls).toContainEqual(['translate', 0, surfacingDrop(boss)]);
    expect(calls.map(([name]) => name)).toEqual([
      'save',
      'beginPath',
      'rect',
      'clip',
      'translate',
      'draw',
      'restore',
    ]);
  });
});
