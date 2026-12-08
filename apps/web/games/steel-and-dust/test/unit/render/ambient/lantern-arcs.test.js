import { describe, expect, it } from 'vitest';
import { drawLanternArcs } from '../../../../src/render/scene/ambient/lantern-arcs.js';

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
const colors = { lamps: ['amber', 'hot'] };

describe("the stand-in boss's lantern on the roof", () => {
  it("wraps his thunder bolt in fog with an amber core, as his lantern's light", () => {
    const { painter, calls } = recorder();
    const bolt = { kind: 'thunderBolt', x: 200, y: 170, direction: 1 };
    drawLanternArcs(painter, { game: { camera: { x: 0 }, projectiles: [bolt] }, sprites, colors });

    expect(calls.filter((call) => call === 'puff').length).toBeGreaterThan(3);
    expect(calls).toContain('amber');
    expect(calls).toContain('hot');
  });

  it('draws nothing with no bolt in the air', () => {
    const { painter, calls } = recorder();
    drawLanternArcs(painter, { game: { camera: { x: 0 }, projectiles: [] }, sprites, colors });

    expect(calls).toEqual([]);
  });
});
