import { describe, expect, it } from 'vitest';
import { drawCollapse } from '../../../../src/render/scene/collapse-dust.js';

const COLORS = { dust: '#d8b07c' };
const BLOCK = { x: 140, ceiling: 144, floor: 184, size: [40, 32], stays: true, landedAt: 100 };

function recorded() {
  const [frames, grains] = [[], []];
  const context = {
    save() {},
    restore() {},
    scale() {},
    translate: (x, y) => frames.push({ x, y }),
    drawImage: (_, left) => Object.assign(frames.at(-1), { left }),
  };
  const painter = {
    context,
    use: () => painter,
    alpha: () => painter,
    rect: (x, y) => grains.push({ x, y }) && painter,
  };

  return { painter, frames, grains };
}

const piece = (height) => ({ ready: true, image: { height } });
const FX = { 'dig-roll': piece(26), 'dig-plume': piece(56) };

function drawnAt(age, { block = BLOCK, fx = FX, terrain = null } = {}) {
  const drawn = recorded();
  const game = { tickCount: 100 + age, terrain };
  drawCollapse(drawn.painter, { block, game, fx, colors: COLORS });

  return drawn;
}

describe('the dust of a block of footing that comes down', () => {
  it('rolls along the floor to both sides, farther as it goes', () => {
    const reach = (age) => Math.max(...drawnAt(age).frames.map(({ x }) => Math.abs(x - BLOCK.x)));
    const { frames } = drawnAt(20);

    expect(Math.min(...frames.map(({ x }) => x))).toBeLessThan(BLOCK.x - 30);
    expect(Math.max(...frames.map(({ x }) => x))).toBeGreaterThan(BLOCK.x + 30);
    expect(reach(20)).toBeGreaterThan(reach(4));
  });

  it('follows the floor down a tread', () => {
    const terrain = {
      ground: [
        { x: 0, y: 184 },
        { x: 150, y: 184 },
        { x: 150, y: 192 },
        { x: 400, y: 192 },
      ],
      water: [],
      platforms: [],
    };
    const feet = drawnAt(20, { terrain }).frames.map(({ y }) => y);

    expect(new Set(feet).size).toBeGreaterThan(1);
  });

  it('pours on out of the scar over the block and hangs in the air after the dust has gone', () => {
    const late = drawnAt(120);

    expect(late.frames).toEqual([]);
    expect(late.grains.length).toBeGreaterThan(5);
  });

  it('is over in a while, and never raised by a block that names no landing', () => {
    expect(drawnAt(400).grains).toEqual([]);
    expect(drawnAt(20, { block: { ...BLOCK, landedAt: undefined } }).grains).toEqual([]);
  });

  it('still pours when its pictures did not load', () => {
    const { frames, grains } = drawnAt(10, { fx: null });

    expect(frames).toEqual([]);
    expect(grains.length).toBeGreaterThan(0);
  });
});
