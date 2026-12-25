import { hashInt, noise3 } from '../../sim/core.js';
import { between, unit } from '../vectors.js';
import { NOISE_KEYS, WARP } from './shape.js';

const OWN_CAVE = 0.72;
const ALIVE = 0.9;
const LANDING = 44;

// the drawn road is bent by noise, so the straight link is bent the other way to land on it
function onRoad(at, { radius, seed }) {
  const wave = radius / WARP.width;
  const bend = WARP.reach / radius;
  let spot = at;
  for (let i = 0; i < 4; i++) {
    const moved = [0, 1, 2].map((axis) =>
      noise3(spot[0] * wave, spot[1] * wave, spot[2] * wave, seed + NOISE_KEYS.warp + axis),
    );
    spot = unit(at.map((part, axis) => part - bend * moved[axis]));
  }

  return spot;
}

function linksByHub({ network, crests }) {
  const byHub = network.hubs.map(() => []);
  network.links.forEach((link, i) => {
    if (crests[i].life > ALIVE) {
      byHub[link.from].push({ link, other: link.to, top: crests[i].tops[0] });
      byHub[link.to].push({ link, other: link.from, top: crests[i].tops[3] });
    }
  });

  return byHub;
}

export function caveHubs(ridges) {
  const { network } = ridges;

  return linksByHub(ridges)
    .map((links, id) => ({ id, links, at: onRoad(network.hubs[id].at, network) }))
    .filter(({ id, links }) => links.length && hashInt(network.seed, id, 61) / 2 ** 32 < OWN_CAVE)
    .map(({ id, links, at }) => ({ id, links, at, top: links[0].top }));
}

export function roadsFrom(network, hub, readPlace) {
  const from = network.hubs[hub.id].at;

  return [...hub.links]
    .sort((one, other) => other.link.length - one.link.length)
    .map(({ link, other }) => {
      const to = network.hubs[other].at;
      const long = link.length * network.radius;
      const placeAt = (metres) =>
        readPlace(onRoad(unit(between(from, to, metres / long)), network));

      return {
        long,

        spotAt(metres) {
          if (metres > long * 0.62) {
            return null;
          }

          const [spot, ahead] = [placeAt(metres), placeAt(metres + 6)];
          const step = Math.hypot(ahead.x - spot.x, ahead.y - spot.y);

          return {
            x: spot.x,
            y: spot.y,
            across: { x: -(ahead.y - spot.y) / step, y: (ahead.x - spot.x) / step },
          };
        },
      };
    });
}

export function landingSpots(ridges) {
  const { network } = ridges;

  return caveHubs(ridges).flatMap((hub) =>
    hub.links.map(({ link, other }) => {
      const long = link.length * network.radius;
      const [from, to] = [network.hubs[hub.id].at, network.hubs[other].at];

      return onRoad(unit(between(from, to, Math.min(1, LANDING / long))), network);
    }),
  );
}
