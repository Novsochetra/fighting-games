import { describe, expect, it } from 'vitest';
import { SPRING } from '../../../../src/data/backdrops/neak-pean-air-island-spring.js';
import { NEAK_PEAN } from '../../../../src/data/backdrops/neak-pean.js';
import { duskShare } from '../../../../src/render/scene/ambient/np-island/dusk-tree.js';
import { drawNpIsland } from '../../../../src/render/scene/ambient/np-island/index.js';
import { cameDown, ticksFree } from '../../../../src/render/scene/ambient/np-island/spring.js';
import { pictureRecorder, picturesOf } from '../../../support/picture-recorder.js';

const SIZE = [30, 40];
const DUSK_TREE = { part: 'duskTree', name: 'dress/is-tree-dusk-0', x: 0, y: 85 };
const names = SPRING.streams.flatMap(({ frames }) => frames);
const sprites = picturesOf(
  Object.fromEntries([...names, DUSK_TREE.name].map((name) => [name, SIZE])),
);

function drawnBy(effect, boss, tick = 0) {
  const { painter, drawn } = pictureRecorder();
  drawNpIsland(painter, { effect, game: { boss }, tick, cameraX: 0, sprites });

  return drawn;
}

const freedFor = (time) => ({ yielding: { phase: 'falseNagaFrees', time } });
const still = { yielding: { phase: 'rest', time: 3 } };

describe('the healing water of the island', () => {
  it('loads every picture it runs in', () => {
    expect(names.filter((name) => !NEAK_PEAN.fx.includes(name))).toEqual([]);
  });

  it('wells up under the door first and is there in all its streams at last', () => {
    const seen = [1, 20, 50, 100].map((time) => drawnBy(SPRING, freedFor(time)).length);

    expect(seen[0]).toBe(0);
    expect(seen[1]).toBe(1);
    expect(seen[2]).toBe(3);
    expect(seen[3]).toBe(SPRING.streams.length);
  });

  it('runs as long as the hero is there', () => {
    expect(ticksFree(still)).toBe(Infinity);
    expect(drawnBy(SPRING, still, 0)).toHaveLength(SPRING.streams.length);
    expect(drawnBy(SPRING, still, 5000)).toHaveLength(SPRING.streams.length);
  });

  it('comes down from the top on its own time', () => {
    const comes = { from: 40, ticks: 20 };

    expect([30, 40, 50, 60, 90].map((time) => cameDown(comes, time))).toEqual([0, 0, 0.5, 1, 1]);
  });
});

describe("the great tree in the overload's dusk", () => {
  const overload = { columns: [{}], startup: 20, active: 80, recovery: 20 };

  it('is paler behind the hero while the light is drawn out of noon, and as it was after', () => {
    expect(duskShare({ move: overload, moveTime: 50 })).toBe(1);
    expect(duskShare({ move: overload, moveTime: 12 })).toBeCloseTo(0.5);
    expect(duskShare({ move: overload, moveTime: 119 })).toBe(0);
    expect(drawnBy(DUSK_TREE, { move: overload, moveTime: 50 })).toHaveLength(1);
  });

  it('is left alone by every other move', () => {
    expect(duskShare({ move: { startup: 20, active: 80 }, moveTime: 50 })).toBe(0);
    expect(duskShare(null)).toBe(0);
    expect(drawnBy(DUSK_TREE, null)).toHaveLength(0);
  });
});
