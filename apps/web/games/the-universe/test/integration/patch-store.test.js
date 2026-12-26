import { beforeEach, describe, expect, it } from 'vitest';
import { SHAPE, SHAPE_FRAG, SHAPE_VERT } from '../../src/land/patch/patch-shader.js';
import { SLOTS } from '../../src/land/patch/patch-shape.js';
import { PatchStore } from '../../src/land/patch/patch-store.js';

const PATCHES = [
  [-1, -1, 1, 0],
  [0, -1, 1, 0],
  [0, 0, 1, 3],
];
const DETAILS = [10, 20, 30];

function paperRenderer(store) {
  const drawn = [];

  return {
    drawn,
    setRenderTarget() {},

    render() {
      const { geometry, material } = store.quads;
      const { aSlot, aDetail } = geometry.attributes;
      drawn.push({
        material,
        slots: [...aSlot.array.slice(0, geometry.instanceCount)],
        details: [...aDetail.array.slice(0, geometry.instanceCount)],
      });
    },
  };
}

describe('the store of the land', () => {
  let store, renderer, land;
  const ask = (patches = PATCHES) => {
    const slots = new Float32Array(patches.length);
    store.nextFrame();
    store.place({ land, material: 'rock', patches, details: DETAILS }, slots);
    store.draw(renderer);

    return [...slots];
  };

  beforeEach(() => {
    store = new PatchStore();
    renderer = paperRenderer(store);
    land = store.newLand();
  });

  it('works out each patch once while the land stands still', () => {
    const slots = ask();
    expect(renderer.drawn).toEqual([{ material: 'rock', slots, details: DETAILS }]);
    expect(ask()).toEqual(slots);
    expect(renderer.drawn).toHaveLength(1);
  });

  it('works out only the patch that is new', () => {
    ask(PATCHES.slice(0, 2));
    const [, , last] = ask();
    expect(renderer.drawn[1].slots).toEqual([last]);
  });

  it('works out every patch again when the land moves', () => {
    ask();
    land = store.newLand();
    ask();
    expect(renderer.drawn[1].slots).toHaveLength(3);
  });

  it('works out every patch again when the graphics chip lost them', () => {
    ask();
    store.forget();
    ask();
    expect(renderer.drawn[1].slots).toHaveLength(3);
  });

  it('hides a patch there is no room for', () => {
    store.slots.count = 2;
    expect(ask()[2]).toBe(-1);
    expect(SLOTS).toBeGreaterThan(420 * 2);
  });
});

describe('the shaders of the store', () => {
  it('have every number filled in', () => {
    [SHAPE, SHAPE_FRAG, SHAPE_VERT].forEach((shader) => {
      expect(shader).not.toMatch(/undefined|NaN|\[object/);
      expect(shader.split('{')).toHaveLength(shader.split('}').length);
    });
  });
});
