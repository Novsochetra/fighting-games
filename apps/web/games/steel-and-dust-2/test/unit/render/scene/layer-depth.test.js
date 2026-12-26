import { describe, expect, it } from 'vitest';
import { byDepth, drawInDepth } from '../../../../src/render/scene/layer-depth.js';

const layer = (name, parallax, order) => ({ layer: { name, parallax, order } });
const placed = [
  layer('sky', 0.02),
  layer('trees', 0.7),
  layer('isle', 0.1),
  layer('sun', 0.1, 0.8),
];

function drawn(among) {
  const names = [];
  drawInDepth([...placed].sort(byDepth), {
    among: among && { ...among, draw: () => names.push('horse') },
    draw: (each) => names.push(each.layer.name),
  });

  return names;
}

describe('the layers of a scene in turn', () => {
  it('are drawn the farthest first, one with an `order` in its own place', () => {
    expect(drawn(null)).toEqual(['sky', 'isle', 'trees', 'sun']);
  });

  it('let who goes by far out pass before the island and behind the nearer trees', () => {
    expect(drawn({ depth: 0.5 })).toEqual(['sky', 'isle', 'horse', 'trees', 'sun']);
  });
});
