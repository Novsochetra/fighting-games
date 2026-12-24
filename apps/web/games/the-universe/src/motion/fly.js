import { clamp, lerp } from '../sim/core.js';

const SLOWEST_CLIMB = 12;
const FASTEST_CLIMB = 160;
const TOUCH_GAP = 0.05;

// from high up the ground looks still, so one fixed climb would feel like no climb at all
export const climbSpeed = (height) => clamp(12 + height * 0.35, SLOWEST_CLIMB, FASTEST_CLIMB);

const softLanding = (height) => 3 + height * 1.8;

function wantedRise(lift, height, boost) {
  const climb = climbSpeed(height) * boost;

  return lift < 0 ? lift * Math.min(climb, softLanding(height)) : lift * climb;
}

export function flyStep({ radius, rise }, { ground, water, ceiling, lift, boost, dt }) {
  const lowest = Math.max(ground, water);
  const wanted = wantedRise(lift, Math.max(0, radius - lowest), boost);
  const speed = lerp(rise, wanted, clamp(dt * 7));

  const next = Math.min(radius + speed * dt, ceiling);
  const isDown = lift < 0 && next <= lowest + TOUCH_GAP;
  const surface = water > ground ? 'water' : 'ground';

  if (isDown) {
    return { radius: lowest, rise: 0, touched: surface };
  }

  return { radius: Math.max(next, lowest), rise: speed, touched: null };
}

export function jetThrust(lift) {
  if (lift > 0) {
    return 1;
  }

  return lift < 0 ? 0.12 : 0.42;
}
