import { describe, expect, it } from 'vitest';
import {
  drawOnTheWing,
  onTheWing,
  sinceFlushed,
} from '../../../../src/render/scene/ambient/flushed.js';
import { picturesOf, pictureRecorder } from '../../../support/picture-recorder.js';

const RISE = 100;
const giant = (state) => ({ x: 150, def: { surfaces: { ticks: RISE } }, ...state });

function drawnAt(since, x) {
  const { painter, drawn } = pictureRecorder();
  const sprites = picturesOf({ up: [20, 16], down: [20, 16] });
  const air = { tick: 0, sprites, game: { boss: giant() } };
  const place = { at: { x }, screenX: x, row: 200 };
  drawOnTheWing(painter, { swimmer: { flies: ['up', 'down'] }, since, place }, air);

  return drawn[0];
}

describe('ducks before a giant who comes up out of the water', () => {
  it('swim until his head breaks it, then are on the wing, then gone', () => {
    expect(sinceFlushed(null)).toBeNull();
    expect(sinceFlushed(giant({ surfacing: RISE }))).toBeNull();
    expect(sinceFlushed(giant({ surfacing: 60 }))).toBe(22);
    expect(sinceFlushed(giant({ surfacing: 0 }))).toBe(82);
    expect(sinceFlushed({ ...giant(), def: { surfaces: { ticks: 200 } } })).toBe(Infinity);
  });

  it('stay for a boss who does not come out of the water', () => {
    expect(sinceFlushed({ x: 100, def: {} })).toBeNull();
  });

  it('come home once he is stone again, and swim on', () => {
    const at = (time) => sinceFlushed(giant({ yielding: { phase: 'rest', time } }));

    expect(at(0)).toBe(-Infinity);
    expect(at(100)).toBe(-60);
    expect(at(160)).toBeNull();
  });

  it('fly up and away from him, and the same way back, the other way round', () => {
    const left = onTheWing(40, { x: 100, bossX: 150 });
    const home = onTheWing(-40, { x: 100, bossX: 150 });

    expect(left.across).toBeLessThan(-40);
    expect(left.up).toBeGreaterThan(30);
    expect(left.direction).toBe(-1);
    expect(home).toEqual({ ...left, direction: 1 });
    expect(onTheWing(40, { x: 200, bossX: 150 }).across).toBe(-left.across);
  });

  it('are drawn from where they swam, and not at all while they are gone', () => {
    expect(drawnAt(0, 200)).toMatchObject({ name: 'up', x: 190, y: 184 });
    expect(drawnAt(40, 200).x).toBeGreaterThan(230);
    expect(drawnAt(Infinity, 200)).toBeUndefined();
    expect(drawnAt(-Infinity, 200)).toBeUndefined();
  });
});
