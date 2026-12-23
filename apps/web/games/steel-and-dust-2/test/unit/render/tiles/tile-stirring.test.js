import { describe, expect, it } from 'vitest';
import { drawLive } from '../../../../src/render/tiles/tile-live.js';
import { stirredFrame } from '../../../../src/render/tiles/tile-stirring.js';

const frames = Array.from({ length: 8 }, (_, i) => ({
  ready: true,
  image: { name: `lotus-${i}`, width: 40 },
}));
const lotus = {
  art: { image: { width: 40 }, frames, period: 20, stirs: { frames: 4, period: 8 } },
  left: 300,
  top: 160,
};
const over = (fighters) =>
  new Set(Array.from({ length: 200 }, (_, tick) => stirredFrame(lotus, { tick, fighters })));

describe('what floats on the moat', () => {
  it('sways through its first frames till a hero comes by, and lets raiders pass', () => {
    const calm = [0, 1, 2, 3];

    expect([...over([])].sort()).toEqual(calm);
    expect(
      [
        ...over([
          { side: 'player', x: 600 },
          { side: 'enemy', x: 320 },
        ]),
      ].sort(),
    ).toEqual(calm);
  });

  it('rocks through its last ones while he is near', () => {
    expect([...over([{ side: 'player', x: 330 }])].sort()).toEqual([4, 5, 6, 7]);
  });

  it('is laid where it lies, among the live pieces of a stretch', () => {
    const drawn = [];
    const context = { drawImage: (image, x, y) => drawn.push([image.name, x, y]) };
    drawLive(context, { live: [lotus], look: { tick: 0, fighters: [{ side: 'player', x: 320 }] } });

    expect(drawn).toEqual([
      [
        `lotus-${stirredFrame(lotus, { tick: 0, fighters: [{ side: 'player', x: 320 }] })}`,
        300,
        160,
      ],
    ]);
  });
});
