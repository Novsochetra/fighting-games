import { describe, expect, it, vi } from 'vitest';
import * as THREE from '../../src/vendor/three/three.module.min.js';
import { makeCrust } from '../../src/sim/terrain.js';
import { PatchStore } from '../../src/land/patch/patch-store.js';
import { PlanetView } from '../../src/view/planet.js';
import { Post } from '../../src/view/post.js';
import { ridgeWorld } from '../support/ridge-world.js';

function standing() {
  const { planet } = ridgeWorld();
  const patches = new PatchStore();
  const light = { uTime: { value: 0 } };
  const view = new PlanetView(makeCrust(42), light, patches);
  Object.assign(view, { p: planet, shape: 'still' });
  const eye = new THREE.Vector3(0, planet.radius + planet.relief, 0);
  const renderer = { setRenderTarget: vi.fn(), render: vi.fn() };
  const look = () => {
    patches.nextFrame();
    view.lod(eye, null, 1);
    patches.draw(renderer);
  };

  return { view, renderer, look };
}

// The caves made the land twice as heavy, and an iPhone 14 Pro worked it out again for every frame.
describe('the land under a player who stands still', () => {
  it('is worked out once, not in every frame', () => {
    const { renderer, look } = standing();
    look();
    look();
    look();
    expect(renderer.render).toHaveBeenCalledTimes(1);
  });

  it('is worked out again when its shape changes', () => {
    const { view, renderer, look } = standing();
    look();
    view.shape = 'moved';
    look();
    expect(renderer.render).toHaveBeenCalledTimes(2);
  });

  it('is not worked out in the shader that draws it', () => {
    const { view } = standing();
    [view.land, view.sea].forEach(({ material }) =>
      expect(material.vertexShader).not.toMatch(/landAt|ridgeBend/),
    );
  });
});

describe('the picture with smooth edges', () => {
  it('is copied out once a frame, however much is drawn into it', () => {
    let copies = 0;
    let target = null;
    const renderer = {
      setRenderTarget: (next) => (target = next),
      setClearColor() {},
      clear() {},
      render: () => (copies += target?.samples > 0),
    };
    const post = new Post(renderer);
    post.resize(300, 600, 4);
    post.start({ isSoft: false });
    for (let i = 0; i < 9; i++) {
      renderer.render();
    }

    post.run();
    expect(copies).toBe(1);
  });
});
