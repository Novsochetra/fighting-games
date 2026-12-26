import { describe, expect, it } from 'vitest';
import { drawAmbient } from '../../../../src/render/scene/ambient/index.js';
import { drawNpLife, placeMover } from '../../../../src/render/scene/ambient/np-life.js';
import { placeOnPath } from '../../../../src/render/scene/ambient/np-paths.js';
import { pictureRecorder, picturesOf } from '../../../support/picture-recorder.js';

const sprites = picturesOf({ 'fish-0': [20, 10], 'fish-1': [20, 10] });
const view = { cameraX: 0, hero: 0, parallax: 1 };
const swim = { kind: 'swim', x: [100, 200], y: 150, ticks: 100, rest: 20 };
const fish = { frames: ['fish-0', 'fish-1'], period: 10, path: swim };

function drawnBy(mover, air = {}) {
  const { painter, drawn } = pictureRecorder();
  drawNpLife(painter, {
    effect: { movers: [mover] },
    tick: 0,
    cameraX: 0,
    sprites,
    game: null,
    ...air,
  });

  return drawn;
}

describe('the ways small things go', () => {
  it('swims to and fro, turned the way it goes', () => {
    expect(placeOnPath(swim, 0, view)).toMatchObject({ x: 100, direction: 1 });
    expect(placeOnPath(swim, 100, view).x).toBe(200);
    expect(placeOnPath(swim, 170, view).direction).toBe(-1);
  });

  it('holds a dragonfly on a spot, then darts it to the next', () => {
    const path = {
      kind: 'hover',
      spots: [
        [10, 50],
        [40, 60],
      ],
      stay: 30,
      dart: 10,
    };

    expect(placeOnPath(path, 0, view)).toMatchObject({ x: 10, direction: 1 });
    expect(placeOnPath(path, 40, view).x).toBe(40);
  });

  it('keeps a crossing and a leap away between their turns', () => {
    const cross = { kind: 'cross', from: [0, 0], to: [100, 0], ticks: 50, every: 200 };
    const leap = { kind: 'leap', from: [0, 180], to: [20, 180], height: 20, ticks: 40, every: 90 };

    expect(placeOnPath(cross, 25, view).x).toBe(50);
    expect(placeOnPath(cross, 60, view)).toBeNull();
    expect(placeOnPath(leap, 20, view).y).toBe(160);
    expect(placeOnPath(leap, 50, view)).toBeNull();
  });

  it('moves a pass by the hero walking, not by time', () => {
    const pass = { kind: 'pass', from: [0, 0], to: [100, 0], when: [400, 600] };

    expect(placeOnPath(pass, 0, { ...view, hero: 500 }).x).toBe(50);
    expect(placeOnPath(pass, 0, { ...view, hero: 300 })).toBeNull();
    expect(placeOnPath(pass, 0, { ...view, hero: null })).toBeNull();
  });
});

describe('the small life of a zone', () => {
  it('lays a mover by its middle against the camera and its parallax', () => {
    const [shown] = drawnBy({ ...fish, parallax: 0.5 }, { cameraX: 40 });

    expect(shown).toMatchObject({ name: 'fish-0', x: 70, y: 145 });
  });

  it('turns its picture as it swims back', () => {
    const [shown] = drawnBy(fish, { tick: 170 });

    expect(shown.isFlipped).toBe(true);
  });

  it('is run by the ambient engine as npLife', () => {
    const { painter, drawn } = pictureRecorder();
    const effects = [{ kind: 'npLife', plane: 'over', movers: [fish] }];
    drawAmbient(painter, {
      effects,
      plane: 'over',
      tick: 0,
      cameraX: 0,
      sprites,
      colors: {},
    });

    expect(drawn).toHaveLength(1);
  });

  it('shows a wet one only while water stands over it', () => {
    const wet = { ...fish, wet: true };
    const under = { from: 0, to: 400, level: 100, lake: true };
    const gameWith = (water) => ({ terrain: { platforms: [], water }, boats: [] });

    expect(drawnBy(wet, { game: gameWith([under]) })).toHaveLength(1);
    expect(drawnBy(wet, { game: gameWith([]) })).toHaveLength(0);
    expect(drawnBy(wet)).toHaveLength(0);
  });

  it('carries one aboard with the raft, and hides it where none crosses', () => {
    const rider = { ...fish, aboard: true };

    const placeWith = (boats) => placeMover(rider, { tick: 0, cameraX: 0, game: { boats } });

    expect(placeWith([{ x: 40 }]).x).toBe(140);
    expect(placeWith([])).toBeNull();
  });
});
