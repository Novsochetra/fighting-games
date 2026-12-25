import { CHANNELS } from './light-channels.js';

export function setLight(shape, light, { prefix, Attribute }) {
  const count = light.length / CHANNELS;
  ['Inner', 'SeenA', 'SeenB', 'Toward'].forEach((name, part) => {
    const data = new Float32Array(count * 4);
    for (let i = 0; i < count; i++) {
      data.set(light.subarray(i * CHANNELS + part * 4, i * CHANNELS + part * 4 + 4), i * 4);
    }

    shape.setAttribute(`${prefix}${name}`, new Attribute(data, 4));
  });
}
