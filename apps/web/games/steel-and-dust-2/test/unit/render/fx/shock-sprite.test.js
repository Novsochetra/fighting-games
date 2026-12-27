import { describe, expect, it } from 'vitest';
import { drawShockwaves } from '../../../../src/render/fx/shockwaves.js';

const wave = { x: 100, y: 184, direction: -1, time: 4 };

function drawn(shock) {
  const calls = [];
  const context = {
    save() {},
    restore() {},
    translate() {},
    scale() {},
    drawImage: (image, sx) => calls.push(`${image} from ${sx}`),
  };
  const painter = { context, use: () => painter, rect: () => calls.push('peak') };
  const sheets = {
    ready: { thundermasterShock: true },
    images: { thundermasterShock: 'lightning' },
    tints: null,
  };
  drawShockwaves(painter, [shock], sheets);

  return calls;
}

describe('a shock that runs along the road', () => {
  it("is Thunder Master's painted lightning, frame by frame, where his slam sent it", () => {
    expect(drawn({ ...wave, sprite: 'thundermasterShock' })).toEqual(['lightning from 73']);
    expect(drawn({ ...wave, time: 6, sprite: 'thundermasterShock' })).toEqual(['lightning from 0']);
  });

  it("is a ridge of broken road for everyone else's", () => {
    expect(new Set(drawn(wave))).toEqual(new Set(['peak']));
  });
});
