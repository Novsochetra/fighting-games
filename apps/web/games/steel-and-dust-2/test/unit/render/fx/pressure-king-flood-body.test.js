import { describe, expect, it } from 'vitest';
import {
  drawFloodBody,
  lapsOver,
  swells,
} from '../../../../src/render/fx/pressure-king-flood-body.js';

const WATER = 'ts-pool-water-back';
const PICTURE = 1088;
const flood = { left: 0, right: 384, floor: 176, time: 90 };

const backdropOf = (ready) => ({
  zoneScenes: {
    byName: {
      pool: { layers: [WATER, `${WATER}-turned`].map((name) => ({ name, ready, image: name })) },
    },
  },
});

function drawn(options) {
  const calls = { images: [], bars: [] };
  const context = {
    drawImage: (...box) => calls.images.push(box),
    fillRect: (...box) => calls.bars.push({ alpha: context.globalAlpha, box }),
  };
  drawFloodBody(context, flood, {
    depth: 10,
    isHit: false,
    backdrop: backdropOf(true),
    ...options,
  });

  return calls;
}

describe("the water of the Pressure King's flood", () => {
  it('covers a stretch without a gap, from one picture to the other turned round', () => {
    const laps = lapsOver({ along: 300, width: 500 });
    expect(laps.reduce((sum, { width }) => sum + width, 0)).toBe(500);
    expect(laps.map(({ offset }) => offset)).toEqual([0, 72, 444]);

    const [first, second] = laps;
    expect([first.name, second.name]).toEqual([WATER, `${WATER}-turned`]);
    // the same column of the painting on both sides of the seam
    expect(PICTURE - 1 - second.from).toBe(first.from + first.width - 1);
  });

  it('has a face and a foot that are not straight, over the whole screen and a shake past it', () => {
    const pieces = swells({ left: -8, right: 392, time: 90 });
    expect(pieces[0].x).toBe(-8);
    expect(pieces.reduce((sum, { width }) => sum + width, 0)).toBe(400);
    expect(new Set(pieces.map(({ lift }) => lift)).size).toBeGreaterThan(2);
    expect(new Set(pieces.map(({ hang }) => hang)).size).toBeGreaterThan(2);
  });

  it('is the painted water, a pixel to a pixel, with nothing laid over it but its crest', () => {
    const { images, bars } = drawn();
    expect(images.length).toBeGreaterThan(0);
    for (const [, , , width, height, x, y, wide, tall] of images) {
      expect([wide, tall]).toEqual([width, height]);
      expect([x, y].every(Number.isInteger)).toBe(true);
    }

    expect(bars.every(({ box: [, , , height] }) => height === 1)).toBe(true);
  });

  it('is lit up as the lightning strikes, and its ripples still show', () => {
    const light = drawn({ isHit: true }).bars.filter(({ box: [, , , height] }) => height > 1);
    expect(light.length).toBeGreaterThan(0);
    expect(light.every(({ alpha }) => alpha < 0.3)).toBe(true);
  });

  it('waits for its pictures', () => {
    expect(drawn({ backdrop: backdropOf(false) }).images).toEqual([]);
    expect(drawn({ backdrop: undefined }).images).toEqual([]);
  });
});
