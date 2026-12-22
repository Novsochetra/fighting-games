import { axesFrom } from '../lib/axes.js';
import { TAU, clamp } from '../lib/scalar.js';
import { add, scale } from '../lib/vectors.js';

export function createJet({ x, y, z, heading }, flight) {
  return {
    x,
    y,
    z,
    heading,
    pitch: 0,
    bank: 0,
    speed: flight.cruise,
    burner: 0,
    throttle: 0.7,
    turnRate: 0,
    pitchRate: 0,
    bankRate: 0,
    climbRate: 0,
    load: 1,
    rollLeft: 0,
    rollSide: 1,
    ground: 0,
    overWater: false,
    pullingUp: false,
    flight,
  };
}

export const spotOf = (jet) => [jet.x, jet.y, jet.z];

export const pathOf = (jet) => axesFrom(jet.heading, jet.pitch, 0)[2];

export const velocityOf = (jet) => scale(pathOf(jet), jet.speed);

export function rollAngle({ rollLeft, rollSide }) {
  const done = 1 - rollLeft;

  return rollLeft > 0 ? rollSide * TAU * (done * done * (3 - 2 * done)) : 0;
}

export const bodyAxes = (jet) =>
  axesFrom(
    jet.heading,
    jet.pitch + clamp(jet.pitchRate * 0.14, -0.12, 0.12),
    jet.bank + rollAngle(jet),
  );

// A barrel roll also swings the jet round a small circle, or it reads as a spin on a stick.
export function drawnSpot(jet) {
  const roll = rollAngle(jet);
  if (roll === 0) {
    return spotOf(jet);
  }

  const [right, up] = axesFrom(jet.heading, jet.pitch, 0);
  const swing = add(scale(right, Math.sin(roll) * 2.4), scale(up, (1 - Math.cos(roll)) * 1.8));

  return add(spotOf(jet), swing);
}
