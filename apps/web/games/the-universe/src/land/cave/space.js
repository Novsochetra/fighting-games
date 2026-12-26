import { along, apart, dot, minus, scale, size, unit } from '../vectors.js';
import { caveSpace, nearPart, slopeAt } from './field.js';
import { ballsAround, isInBall } from './part-balls.js';

const FINEST = 0.12;
const FARTHEST_DOWN = 160;
const BODY = 0.55;
const EDGE = 40;
const DRY = 0.3;
const WADE = 1.05;
const CLEAR_WAY = 34;

function isBefore({ kind, at, out, wide }, spot) {
  if (kind === 'sky') {
    return apart(spot, at) < wide * 1.35 + 1;
  }

  const from = minus(spot, at);
  const ahead = dot(from, out);

  return (
    ahead > -4 && ahead < CLEAR_WAY && size(along(from, out, -ahead)) < wide * 1.2 + ahead * 0.35
  );
}

export class CaveSpace {
  constructor(plans, land) {
    this.plans = plans;
    this.balls = new Map(plans.map((plan) => [plan, ballsAround(plan)]));
    this.land = land;
  }

  planAt(at) {
    let near = null;
    let least = EDGE;
    for (const plan of this.plans) {
      const beyond = apart(at, plan.middle) - plan.reach;
      if (beyond < least) {
        [near, least] = [plan, beyond];
      }
    }

    return near;
  }

  // below zero in open air, whether that is the sky or a cave
  openness(at, plan = this.planAt(at)) {
    const above = size(at) - this.land(unit(at));
    if (above > 0) {
      return plan ? Math.min(-above * 0.5, caveSpace(plan, at)) : -above * 0.5;
    }

    return plan ? caveSpace(plan, at) : -above;
  }

  isInside(at) {
    const plan = this.planAt(at);

    return !!plan && size(at) < this.land(unit(at)) && caveSpace(plan, at) < 0;
  }

  isHole(up, high = this.land(up)) {
    const at = scale(up, high - 0.4);
    const plan = this.planAt(at);

    return !!plan && isInBall(this.balls.get(plan), at) && caveSpace(plan, at) < 0;
  }

  isInFront(up) {
    return this.plans.some(({ openings }) =>
      openings.some((opening) => isBefore(opening, scale(up, size(opening.at)))),
    );
  }

  // eyes over the water of a pool do not look out from under it
  abovePool(eyes, at) {
    const pool = this.planAt(eyes)?.pool;
    if (!pool) {
      return at;
    }

    const [high, low] = [eyes, at].map((spot) => dot(minus(spot, pool.at), pool.up));
    const isOver = apart(at, pool.at) < pool.wide && high > -WADE && low < DRY;

    return isOver ? along(at, pool.up, DRY - low) : at;
  }

  reachAlong(from, way, { most, body = 0 }) {
    const whole = this.planAt(from) ?? this.planAt(along(from, way, most));
    const plan = whole && nearPart(whole, along(from, way, most / 2), most / 2 + 9);
    let far = 0;

    while (far < most) {
      const open = -this.openness(along(from, way, far), plan) - body;
      if (open <= 0) {
        return far;
      }

      far += Math.max(FINEST, open * 0.75);
    }

    return most;
  }

  floorUnder(at) {
    const up = unit(at);
    const land = this.land(up);
    const isFalling = size(at) >= land ? this.isHole(up) : this.isInside(at);
    if (!isFalling) {
      return land;
    }

    const top = scale(up, Math.min(size(at), land - 0.05));

    const floor = size(top) - this.reachAlong(top, scale(up, -1), { most: FARTHEST_DOWN });

    return Math.max(floor, this.wadeAt(at));
  }

  wadeAt(at) {
    const pool = this.planAt(at)?.pool;
    const isIn = pool && apart(at, pool.at) < pool.wide && dot(minus(at, pool.at), pool.up) > -WADE;

    return isIn ? size(pool.at) - WADE : 0;
  }

  roofOver(at) {
    if (!this.isInside(at)) {
      return Infinity;
    }

    const up = unit(at);
    const far = this.reachAlong(at, up, { most: 60 });

    return far < 60 && size(at) + far < this.land(up) ? size(at) + far : Infinity;
  }

  besideWalls(at) {
    const plan = this.planAt(at);
    if (!plan) {
      return at;
    }

    let spot = at;
    for (let i = 0; i < 4; i++) {
      const space = caveSpace(plan, spot);
      if (space < -BODY || size(spot) > this.land(unit(spot))) {
        return spot;
      }

      const up = unit(spot);
      const slope = slopeAt(plan, spot);
      const flat = along(slope, up, -dot(slope, up));
      const steep = size(flat);
      if (steep < 0.2) {
        return spot;
      }

      spot = along(spot, unit(flat), -Math.min(1, (space + BODY) / Math.max(0.5, steep)));
    }

    return spot;
  }
}
