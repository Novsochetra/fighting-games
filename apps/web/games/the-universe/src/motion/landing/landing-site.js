import { clamp, lerp, smooth } from '../../sim/core.js';

const NARROWEST = 0.22;
const WIDEST = 1.37;
const TOO_WET = -1;
const TURNS = [0, -0.35, 0.35, -0.8, 0.8];
const REACHES = [0.45, 0.7, 1];
const TOO_STEEP = 1.7;

// a ship just over the trees lands near them, one far out can choose the whole side it sees
export const siteReach = (high) => lerp(NARROWEST, WIDEST, smooth(0.08, 1, high));

const isWithin = (up, reach) => (aim) => aim.dot(up) >= Math.cos(reach);

const best = (aims, rate) =>
  aims.reduce(
    (found, aim) => {
      const score = rate(aim);

      return score > found.score ? { aim, score } : found;
    },
    { aim: null, score: -Infinity },
  );

// a site right below leaves no room to glide, so the ship would fall on it nose first
export function glideRoom(up, high) {
  const wanted = clamp(high * 0.8, 0.04, 0.42);

  return (aim) => -TOO_STEEP * smooth(wanted, wanted * 0.3, up.angleTo(aim));
}

export function sitesAhead({ up, ahead, high }) {
  const flat = ahead.clone().addScaledVector(up, -ahead.dot(up));
  if (flat.length() < 0.05) {
    return [];
  }

  flat.normalize();
  const far = clamp(0.08 + high * 0.8, 0.08, 0.5);

  return TURNS.flatMap((turn) =>
    REACHES.map((share) =>
      up
        .clone()
        .addScaledVector(flat.clone().applyAxisAngle(up, turn), Math.tan(far * share))
        .normalize(),
    ),
  );
}

export function chooseSite(aims, { up, high, rate }) {
  const near = best(aims.filter(isWithin(up, siteReach(high))), rate);
  if (near.aim && near.score > TOO_WET) {
    return near.aim;
  }

  return best(aims.filter(isWithin(up, WIDEST)), rate).aim ?? near.aim ?? up.clone();
}
