import { describe, expect, it } from 'vitest';
import { WORLD_ART } from '../../../src/art/worlds/index.js';
import { createRenderer } from '../../../src/engine/renderer.js';
import { createView } from '../../../src/engine/view.js';

const NORTH = [
  [1, 0, 0],
  [0, 1, 0],
  [0, 0, 1],
];

// WebGL that only keeps count: what was made, what was deleted, and what a deleted thing is used for.
function createCountingGl() {
  const gone = new Set();
  const misuses = [];
  const answers = {
    getShaderParameter: () => true,
    getProgramParameter: () => true,
    getUniformLocation: (_, name) => ({ name }),
    deleteTexture: (texture) => gone.add(texture),
    bindTexture: (_, texture) => gone.has(texture) && misuses.push(texture),
  };
  const gl = new Proxy(answers, {
    get: (known, name) => known[name] ?? (/^[A-Z0-9_]+$/.test(name) ? name : () => ({ name })),
  });

  return { gl, misuses };
}

const plainWorld = () => ({
  land: { props: [], peaks: [], heights: [], pixels: new Uint8Array(0) },
  clouds: { peaks: [], surface: [] },
  panorama: { pixels: new Uint8Array(0) },
  grain: { pixels: new Uint8Array(0) },
  match: { cells: new Uint8Array(0) },
});

describe('a change of world', () => {
  it('leaves the textures a frame is drawn into alone', () => {
    const { gl, misuses } = createCountingGl();
    const renderer = createRenderer({ getContext: () => gl, width: 0, height: 0 });
    const eyes = { axes: NORTH, lens: [1, 1, 0], eye: [0, 90, 0], eyeInTile: [0, 90, 0] };

    renderer.resize(64, 36);
    renderer.setWorld(plainWorld(), WORLD_ART.tropical);
    renderer.draw({ ...createView('tropical'), ...eyes });
    renderer.setWorld(plainWorld(), WORLD_ART.frozen);
    renderer.draw({ ...createView('frozen'), ...eyes });

    expect(misuses).toEqual([]);
  });
});
