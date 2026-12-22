import { describe, expect, it } from 'vitest';
import { drawFogDevils } from '../../../../src/render/scene/ambient/fog-devils.js';

function recorder() {
  const calls = [];
  const context = { save: () => {}, restore: () => {}, drawImage: () => calls.push('puff') };
  Object.defineProperty(context, 'globalAlpha', { set: () => {} });
  Object.defineProperty(context, 'globalCompositeOperation', { set: () => {} });
  const painter = {
    context,
    use: (colour) => calls.push(colour) && painter,
    alpha: () => painter,
    rect: () => painter,
  };

  return { painter, calls };
}

const sprites = { 'tide-part-0': { ready: true, image: { width: 40, height: 30 } } };

describe("the stand-in boss's storm on the roof", () => {
  it('raises a column of fog puffs for each dust devil, and none for his thunder bolt', () => {
    const { painter, calls } = recorder();
    const devil = { kind: 'dustDevil', x: 200, y: 170 };
    const bolt = { kind: 'thunderBolt', x: 100, y: 170, direction: 1 };
    const game = { camera: { x: 0 }, projectiles: [devil, bolt] };
    drawFogDevils(painter, { tick: 0, game, sprites });

    expect(calls).toEqual(Array(7).fill('puff'));
  });

  it('draws nothing with no storm up', () => {
    const { painter, calls } = recorder();
    drawFogDevils(painter, { tick: 0, game: { camera: { x: 0 }, projectiles: [] }, sprites });

    expect(calls).toEqual([]);
  });
});
