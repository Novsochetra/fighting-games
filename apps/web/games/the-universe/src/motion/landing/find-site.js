import { landingSpots } from '../../land/ridge/roads.js';
import { Rng } from '../../sim/core.js';
import { Vector3 } from '../../vendor/three/three.module.min.js';
import { chooseSite, glideRoom, sitesAhead } from './landing-site.js';
import { siteWorth } from './site-worth.js';

const ANYWHERE = 260;
const NEAR_A_CAVE = 1.4;

const anywhere = () =>
  Array.from({ length: ANYWHERE }, (_, i) => new Vector3(...new Rng(i + 1, 5).dir()));

function sitesByCaves(view) {
  view.settleRidges();
  const { ridges } = view.ridge;

  return ridges ? landingSpots(ridges).map((spot) => new Vector3(...spot)) : [];
}

export function findSite(world, { way, sun }) {
  const up = way.from.clone().normalize();
  const ahead = new Vector3(0, 0, 1).applyQuaternion(way.turn);
  const high = way.from.length() / world.planet.radius - 1;

  const byCaves = sitesByCaves(world.view);
  const isByCave = new Set(byCaves);
  const aims = [up, ...sitesAhead({ up, ahead, high }), ...anywhere(), ...byCaves];

  const worth = siteWorth(world, { up, sun });
  const room = glideRoom(up, high);
  const rate = (aim) => worth(aim) + room(aim) + (isByCave.has(aim) ? NEAR_A_CAVE : 0);

  return chooseSite(aims, { up, high, rate });
}
