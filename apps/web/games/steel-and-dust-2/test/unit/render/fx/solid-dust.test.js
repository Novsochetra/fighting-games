import { describe, expect, it } from 'vitest';
import { drawParticles } from '../../../../src/render/fx/particles.js';
import { drawSolidChip } from '../../../../src/render/fx/solid-dust.js';
import { boundsOf, drawnRects, recordingPainter } from './fx-recorder.js';

const FLYING = { x: 100, y: 150, vx: 1, vy: -2, life: 40, maxLife: 40, color: '#a8583a' };

function chip(fields) {
  const { painter, log } = recordingPainter();
  drawSolidChip(painter, { ...FLYING, ...fields });

  return drawnRects(log);
}

const spots = (rects) => rects.map(({ x, y }) => `${x},${y}`).join(' ');

describe('a chip broken off', () => {
  // Bug: what flew out of a floor or a wall was squares of one colour, two pixels by two.
  it('is a small drawn piece in more than one tone, no square', () => {
    const rects = chip({});
    const { left, right, top, bottom } = boundsOf(rects);

    expect(new Set(rects.map(({ color }) => color)).size).toBeGreaterThan(1);
    expect(rects.length).toBeLessThan((right - left) * (bottom - top));
  });

  it('turns over as it flies, and lies still', () => {
    const turns = [40, 35, 30, 26].map((life) => spots(chip({ life })));
    const lying = [40, 35, 30, 26].map((life) => spots(chip({ life, vy: 0 })));

    expect(new Set(turns).size).toBe(4);
    expect(new Set(lying).size).toBe(1);
  });
});

describe('dust that drifts off the foot of a step', () => {
  const puff = { ...FLYING, kind: 'dust', size: 2, y: 180 };
  const floorAt = (x) => (x < 90 ? 168 : 184);
  const drawnAt = (x) => {
    const { painter, log } = recordingPainter();
    drawParticles(painter, [{ ...puff, x }], { solidDust: true, floorAt });

    return drawnRects(log).length;
  };

  it('is not seen on the face of it', () => {
    expect(drawnAt(100)).toBeGreaterThan(0);
    expect(drawnAt(80)).toBe(0);
  });
});
