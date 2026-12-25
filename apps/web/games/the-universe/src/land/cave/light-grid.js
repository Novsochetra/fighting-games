import { apart } from '../vectors.js';
import { openNodes, sightOver } from './air-nodes.js';
import { CHANNELS, TOWARD } from './light-channels.js';
import { leanToLight } from './light-lean.js';

const SPREADS = 16;
const KEPT = 0.87;
const SOAKS = 3;
const FARTHEST_OPENING = 130;
const LAMP_REACH = 26;
const AROUND = [-1, 0, 1].flatMap((i) =>
  [-1, 0, 1].flatMap((j) => [-1, 0, 1].map((layer) => [i, j, layer])),
);

function skyFrom(place, light, { openings, sight }) {
  let sky = 0;
  openings.forEach(({ at, wide }, i) => {
    const far = apart(place, at);
    const seen = far < FARTHEST_OPENING ? sight(place, at) : 0;
    const face = wide * wide * 1.5;
    light[4 + i] = seen;
    sky += (seen * face) / (face + far * far);
  });
  light[0] = Math.min(1, sky);
}

function glowFrom(place, light, { lamps, sight }) {
  for (const { at, power, color } of lamps) {
    const far = apart(place, at);
    if (far < LAMP_REACH) {
      const share = (power * (1 - far / LAMP_REACH) * sight(place, at)) / (1 + far * far * 0.09);
      [0, 1, 2].forEach((part) => {
        light[1 + part] += color[part] * share;
      });
    }
  }
}

function spreadOnce({ nodes, touching }, light) {
  const sums = new Float32Array(4);
  nodes.forEach(({ isAir }, node) => {
    if (!isAir) {
      return;
    }

    const near = touching[node];
    sums.fill(0);
    near.forEach((other) =>
      sums.forEach((_, part) => (sums[part] += light[other * CHANNELS + part])),
    );
    sums.forEach((sum, part) => {
      const here = node * CHANNELS + part;
      light[here] = Math.max(light[here], (sum / Math.max(4, near.length)) * KEPT);
    });
  });
}

// light that hit a wall goes on from there, a little weaker at each step into the dark
function spread({ index, nodes, side }, light) {
  const around = [1, side, side * side].flatMap((step) => [step, -step]);
  const touching = nodes.map(({ id }) =>
    around.map((step) => index[id + step] ?? -1).filter((other) => nodes[other]?.isAir),
  );

  for (let round = 0; round < SPREADS; round++) {
    spreadOnce({ nodes, touching }, light);
  }
}

// the wall itself lies between a lit place and one in the rock, so the rock beside a cave takes on
// the light in front of it
function soakIn({ index, nodes, side }, light) {
  const around = AROUND.map(([i, j, layer]) => i + (j + layer * side) * side);
  const soaked = new Set(nodes.flatMap(({ isAir }, node) => (isAir ? [node] : [])));

  for (let round = 0; round < SOAKS; round++) {
    const fresh = [];
    nodes.forEach(({ id }, node) => {
      const near = soaked.has(node) ? [] : around.map((step) => index[id + step]);
      const lit = near.filter((other) => soaked.has(other));
      lit.forEach((other) => {
        for (let part = 0; part < CHANNELS; part++) {
          light[node * CHANNELS + part] += light[other * CHANNELS + part] / lit.length;
        }
      });
      if (lit.length) {
        fresh.push(node);
      }
    });
    fresh.forEach((node) => soaked.add(node));
  }
}

export function lightCave(plan, grid, lamps) {
  const air = openNodes(plan, grid);
  const sight = sightOver(air, grid);
  const light = new Float32Array(air.nodes.length * CHANNELS);

  air.nodes.forEach(({ at, isAir }, node) => {
    if (isAir) {
      const here = light.subarray(node * CHANNELS, node * CHANNELS + TOWARD);
      skyFrom(at, here, { openings: plan.openings, sight });
      glowFrom(at, here, { lamps, sight });
    }
  });

  spread(air, light);
  leanToLight(air, light, grid.axes);
  soakIn(air, light);

  return { index: air.index, side: air.side, half: air.half, light };
}
