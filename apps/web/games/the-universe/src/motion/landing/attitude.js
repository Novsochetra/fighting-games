import { Matrix4, Quaternion, Vector3 } from '../../vendor/three/three.module.min.js';
import { clamp, lerp, smooth } from '../../sim/core.js';

const FLARE = -0.15;
const STEP = 0.05;
const LOOK_DOWN = 0.24;
const GENTLE = 0.75;
const STRAIGHT_DOWN = 1.5;

export function facing(up, face) {
  const above = up.clone().normalize();
  const ahead = face.clone().addScaledVector(above, -face.dot(above)).normalize();
  const aside = new Vector3().crossVectors(above, ahead);

  return new Quaternion().setFromRotationMatrix(new Matrix4().makeBasis(aside, above, ahead));
}

const tipped = (level, down) =>
  level.clone().multiply(new Quaternion().setFromAxisAngle(new Vector3(1, 0, 0), down));

// a ship that dives hard at the ground from low down would frighten the eye and swing the camera
function steepness(path, { time, place, course, up }) {
  const high = up.dot(place) / path.end - 1;
  const steepest = lerp(GENTLE, STRAIGHT_DOWN, smooth(0.08, 0.6, high));
  const middle = clamp(time, path.seconds * 0.08, path.seconds * 0.92);
  const moved = path.at(middle + STEP).sub(path.at(middle - STEP));

  return Math.min(steepest, Math.atan2(-moved.dot(up), Math.max(1e-6, moved.dot(course))));
}

// the camera behind the ship keeps looking down, or the ship would hide the place it comes down on
export function attitudeAt(path, { time, place, spare }) {
  const up = place.clone().normalize();
  const course = path.courseAt(place) ?? spare;
  const part = clamp(time / path.seconds);
  const level = facing(up, course);
  const dive = steepness(path, { time, place, course, up });

  const braking = lerp(dive, FLARE, smooth(0.62, 0.88, part));
  const nose = lerp(braking, 0, smooth(0.88, 1, part));

  return {
    ship: tipped(level, nose),
    camera: tipped(level, Math.max(LOOK_DOWN, lerp(dive, LOOK_DOWN, smooth(0.5, 0.95, part)))),
  };
}
