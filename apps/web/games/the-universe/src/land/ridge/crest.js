import { clamp, lerp, smooth } from '../../sim/core.js';
import { apart, between, unit } from '../vectors.js';

const STEEPEST = 0.42;
const SETTLING = 4;
const ABOVE_SEA = [-0.05, 0.02];
const LEAST_ABOVE_GROUND = 0.03;

const landShare = (height, sea) => (sea > -5 ? smooth(...ABOVE_SEA, height - sea) : 1);

function hubTops(network, { ground, sea, amount }) {
  return network.hubs.map(({ at, rise }) => {
    const base = ground(at);
    const life = landShare(base, sea) * amount;

    return { life, top: base + rise * life };
  });
}

// a path nobody could climb is no path, so a low hub rises until the way up to its neighbour is
// gentle enough
function easeSlopes(network, tops, relief) {
  for (let round = 0; round < SETTLING; round++) {
    for (const { from, to } of network.links) {
      const far = apart(network.hubs[from].at, network.hubs[to].at) * network.radius;
      const most = (STEEPEST * far) / relief;
      const [one, other] = [tops[from], tops[to]];
      const life = Math.min(one.life, other.life);
      one.top = Math.max(one.top, lerp(one.top, other.top - most, life));
      other.top = Math.max(other.top, lerp(other.top, one.top - most, life));
    }
  }
}

function crestOf(network, link, tops, { ground, sea }) {
  const [start, end] = [tops[link.from], tops[link.to]];
  const [from, to] = [network.hubs[link.from].at, network.hubs[link.to].at];

  const middle = (share, sway) => {
    const base = ground(unit(between(from, to, share)));
    const wanted = lerp(start.top, end.top, share) - (link.sag + sway) * Math.min(1, start.life);

    return {
      life: landShare(base, sea),
      top: Math.max(wanted, base + LEAST_ABOVE_GROUND),
    };
  };
  const points = [middle(1 / 3, link.sway), middle(2 / 3, -link.sway)];

  return {
    tops: [start.top, points[0].top, points[1].top, end.top],
    life: clamp(Math.min(start.life, end.life) * 3) * Math.min(points[0].life, points[1].life),
  };
}

export function settleCrests(network, land) {
  const tops = hubTops(network, land);
  easeSlopes(network, tops, land.relief);

  return network.links.map((link) => crestOf(network, link, tops, land));
}
