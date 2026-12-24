import { clamp, lerp } from '../sim/core.js';

const FLOAT_HEIGHT = 0.35;
const DIVE_SPEED = 6.5;
const DRIFT_UP = 1.4;
const SHALLOW = 1.5;
const UNDER = 0.45;

const LEVEL_PITCH = -0.28;
const STEADY_PITCH = 0.18;

const waveAt = (time) => Math.sin(time * 1.4) * 0.06;

export const isUnderWater = (radius, sea) => sea > 0 && radius < sea - UNDER;

// the camera behind the astronaut looks down a little even as they swim level
export function swimTilt(pitch, isBehind) {
  if (!isBehind) {
    return clamp(pitch, -1.2, 1.2);
  }

  const tilt = pitch - LEVEL_PITCH;
  const past = Math.max(0, Math.abs(tilt) - STEADY_PITCH);

  return clamp(Math.sign(tilt) * past * 1.3, -1.2, 1.2);
}

function wantedRise(radius, { sea, lift }) {
  if (lift) {
    return lift * DIVE_SPEED;
  }

  return radius > sea - SHALLOW ? DRIFT_UP : 0;
}

// a fall into the sea keeps some of its speed, so a jump from high up goes deeper
const grip = (rise) => (rise < -DIVE_SPEED ? 3 : 9);

export function swimStep({ radius, rise }, water) {
  const { sea, floor, lift, dt, time } = water;
  const surface = sea + FLOAT_HEIGHT + waveAt(time);

  const speed = lerp(rise, wantedRise(radius, water), clamp(dt * grip(rise)));
  const next = Math.max(radius + speed * dt, floor);
  const isFloating = next >= surface - 0.1 && lift >= 0 && speed > -1;

  if (isFloating) {
    return { radius: Math.max(lerp(radius, surface, clamp(dt * 8)), floor), rise: 0 };
  }

  return { radius: next, rise: next === floor ? 0 : speed };
}

export function swimLean({ climb, isUnder }, speed) {
  const lying = (isUnder ? 1.5 : 1.25) - Math.asin(clamp(climb, -1, 1));

  return lerp(0.25, lying, clamp(speed / 3));
}
