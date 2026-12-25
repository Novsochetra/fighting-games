import { along, scale, size } from '../vectors.js';
import { CHANNELS, TOWARD } from './light-channels.js';

const SKY_SHARE = 0.8;
const LEAN = 2.4;

const brightnessOf = (light, node) => {
  const [sky, red, green, blue] = light.subarray(node * CHANNELS, node * CHANNELS + 4);

  return sky * SKY_SHARE + red * 0.3 + green * 0.5 + blue * 0.2;
};

// light comes from where it is brighter, so the way to it is the slope of the light itself
export function leanToLight({ index, nodes, side }, light, axes) {
  const steps = [1, side, side * side];
  const bright = nodes.map((_, node) => brightnessOf(light, node));

  nodes.forEach(({ id, isAir }, node) => {
    if (!isAir) {
      return;
    }

    let open = 0;
    const way = axes.reduce(
      (sum, axis, i) => {
        const [ahead, behind] = [index[id + steps[i]] ?? -1, index[id - steps[i]] ?? -1];
        const [isAhead, isBehind] = [nodes[ahead]?.isAir, nodes[behind]?.isAir];
        open += (isAhead ? 1 : 0) + (isBehind ? 1 : 0);
        const rise =
          (isAhead ? bright[ahead] : bright[node]) - (isBehind ? bright[behind] : bright[node]);

        return along(sum, axis, rise);
      },
      [0, 0, 0],
    );
    const lean = scale(way, LEAN / (bright[node] + 0.02));
    const long = Math.max(1, size(lean));
    light.set([...scale(lean, 1 / long), open / 6], node * CHANNELS + TOWARD);
  });
}
