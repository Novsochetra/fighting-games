import { describe, expect, it } from 'vitest';
import { drawExitCue } from '../../../../src/render/ride/exit-cue.js';

const colors = { glow: 'g', core: 'c', mote: 'm', ring: 'r', arrow: 'a', arrowEdge: 'e' };

function cue(style) {
  const calls = [];
  const context = {
    save: () => {},
    restore: () => {},
    drawImage: (image, ...args) => calls.push(['image', ...args]),
  };
  const painter = {
    context,
    alpha: () => painter,
    use: () => painter,
    rect: (...args) => calls.push(['rect', ...args]) && painter,
  };
  const halo = { ready: true, image: { width: 31, height: 31 } };

  drawExitCue(painter, { x: 100, width: 80, floor: 150, tick: 0, colors, style, halo });

  return calls;
}

describe("a waiting lift's cue", () => {
  it('lays a soft round glow over the deck in place of the column of light', () => {
    const glowing = cue('halo');
    const column = cue('light');

    expect(glowing.filter(([kind]) => kind === 'image')).toEqual([['image', 88, 102, 104, 56]]);
    expect(column.some(([kind, , , , height]) => kind === 'rect' && height === 110)).toBe(true);
    expect(glowing.some(([kind, , , , height]) => kind === 'rect' && height === 110)).toBe(false);
  });
});

describe("a floor in pieces' cue", () => {
  it('is the arrow alone: its pieces breathe dust of their own', () => {
    const [bare, dusty] = [cue('arrow'), cue('dust')];

    expect(bare.length).toBeGreaterThan(0);
    expect(dusty.slice(-bare.length)).toEqual(bare);
    expect(dusty.length).toBeGreaterThan(bare.length);
  });
});
