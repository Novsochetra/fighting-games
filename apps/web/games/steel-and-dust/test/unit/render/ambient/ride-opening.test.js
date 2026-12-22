import { describe, expect, it } from 'vitest';
import {
  bracingShare,
  cellShare,
  drawOpening,
  openedBy,
} from '../../../../src/render/scene/ambient/ride-opening.js';
import { bracesInZone } from '../../../../src/render/ride/carrier.js';

const riding = (time, brace = 40) => ({ stage: { exit: { phase: 'ride', time, brace } } });
const rock = { opens: { x: 50, y: 20, speed: 30 } };

function cellsDrawn(reach) {
  const drawn = [];
  const context = {
    globalAlpha: 1,
    save() {},
    restore() {},
    drawImage: (image, ...box) => drawn.push({ box, alpha: context.globalAlpha }),
  };
  const image = { width: 100, height: 40 };
  drawOpening(context, { image, box: { x: 0, y: 0 }, from: { x: 50, y: 20 }, reach });

  return drawn;
}

describe('rock laid bare before the water as a floor gives', () => {
  it('stays under the water till the floor has given, then comes out so many px a tick', () => {
    expect(openedBy(rock, { stage: {} })).toBe(0);
    expect(openedBy(rock, { stage: { exit: { phase: 'wait', time: 90 } } })).toBe(0);
    expect(openedBy(rock, riding(40))).toBe(0);
    expect(openedBy(rock, riding(44))).toBe(120);
  });

  it('starts where the floor was and thins out toward its edge', () => {
    const from = { x: 50, y: 20 };

    expect(cellShare({ x: 50, y: 20 }, { from, reach: 60 })).toBe(1);
    expect(cellShare({ x: 150, y: 20 }, { from, reach: 60 })).toBe(0);
    expect(cellsDrawn(0)).toEqual([]);

    const cells = cellsDrawn(40);
    expect(cells.some(({ alpha }) => alpha > 0 && alpha < 1)).toBe(true);
    expect(cells.length).toBeLessThan((100 * 40) / 16);
  });

  // the flood went back behind an upright edge, like a curtain
  it('comes out down a slope past the hole, bare first at the water line', () => {
    const from = { x: 0, y: 20 };
    const reachOf = (x, y) =>
      Array.from({ length: 80 }, (_, i) => i * 5).find(
        (reach) => cellShare({ x, y }, { from, reach }) > 0,
      );

    expect(reachOf(200, 60) - reachOf(200, 20)).toBeGreaterThan(80);
    expect(reachOf(20, 60) - reachOf(20, 20)).toBeLessThan(65);
  });

  it('is one whole picture once all of it is out', () => {
    expect(cellsDrawn(400)).toEqual([{ box: [0, 0], alpha: 1 }]);
  });
});

describe('a floor that gives way under water', () => {
  it('has the water go round over it only while it braces', () => {
    const whirl = { braces: true };

    expect(bracingShare({}, null)).toBe(1);
    expect(bracingShare(whirl, { stage: {} })).toBe(0);
    expect(bracingShare(whirl, riding(20))).toBe(0.5);
    expect(bracingShare(whirl, riding(41))).toBe(0);
  });

  it('is drawn with its zone till it goes, and with the heroes from then on', () => {
    const sunk = { carrier: { sunk: true } };

    expect(bracesInZone(sunk, { time: 40, brace: 40 })).toBe(true);
    expect(bracesInZone(sunk, { time: 41, brace: 40 })).toBe(false);
    expect(bracesInZone({ carrier: {} }, { time: 1, brace: 40 })).toBe(false);
    expect(bracesInZone(null, { time: 1, brace: 40 })).toBe(false);
  });
});
