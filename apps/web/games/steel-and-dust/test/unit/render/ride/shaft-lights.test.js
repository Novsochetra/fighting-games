import { describe, expect, it } from 'vitest';
import { drawShaft } from '../../../../src/render/ride/shaft.js';

const picture = (name, width, height) => ({ ready: true, image: { name, width, height } });

function drawn(layer) {
  const calls = [];
  const context = {
    save: () => {},
    restore: () => {},
    drawImage: (image, x, y) => calls.push([image.name, x, y]),
  };
  const art = { shaft: { layers: [layer] } };
  const layout = {
    scroll: 300,
    direction: -1,
    shaftHeight: 400,
    progress: 0.5,
    tick: 0,
    halo: picture('halo', 20, 20),
  };

  drawShaft({ context }, { art, layout, plane: 'back' });

  return calls;
}

describe("a shaft's painted lamps", () => {
  it('glow in the scene halo on the layer, moving with it', () => {
    const wall = { picture: picture('wall', 100, 300), lights: [[40, 60]] };
    const calls = drawn(wall);
    const [, , top] = calls.find(([name]) => name === 'wall');

    expect(calls.find(([name]) => name === 'halo')).toEqual(['halo', 30, top + 50]);
  });

  it('are nothing on a layer without lights', () => {
    const calls = drawn({ picture: picture('wall', 100, 300) });

    expect(calls.map(([name]) => name)).toEqual(['wall']);
  });
});
