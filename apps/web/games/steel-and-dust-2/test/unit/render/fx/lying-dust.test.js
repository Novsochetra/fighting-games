import { describe, expect, it } from 'vitest';
import { drawLyingDust } from '../../../../src/render/fx/lying-dust.js';

const image = {};
const sheets = { ready: { krutDustRing: true }, images: { krutDustRing: image } };
const whole = { shift: 0, floor: 0 };
const burst = {
  ...{ sprite: 'krutDustRing', time: 0, x: 200, y: 184 },
  lies: [
    { ...whole, from: -10, to: 0 },
    { ...whole, from: 0, to: 1, shift: -1 },
  ],
};

function placesAt(transform) {
  const places = [];
  const context = {
    getTransform: () => transform,
    drawImage: (_image, ...[, , , , left, , wide]) => places.push([left, wide]),
  };
  drawLyingDust({ context }, sheets, burst);

  return places;
}

describe('dust that lies on an uneven floor', () => {
  it('is laid run by run, each beside the next', () => {
    expect(placesAt({ a: 2, e: -14352 })).toEqual([
      [190, 10],
      [200, 1],
    ]);
  });

  // Bug: at the shake of Krut's landing the steps of the dust wall showed as a comb of light lines.
  it('goes on half a pixel under its next run while the picture lies between two pixels', () => {
    const lapped = [
      [190, 10],
      [199.5, 1],
      [200, 1],
      [200.5, 1],
    ];

    expect(placesAt({ a: 2, e: -14351.4 })).toEqual(lapped);
    expect(placesAt({ a: 2.06, e: -14352 })).toEqual(lapped);
  });
});
