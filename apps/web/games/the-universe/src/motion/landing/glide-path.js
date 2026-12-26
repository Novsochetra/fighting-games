import { Quaternion, Vector3 } from '../../vendor/three/three.module.min.js';
import { clamp, lerp, smooth } from '../../sim/core.js';

export const HOVER = 13;

const QUICKEST = 2.6;
const SLOWEST = 5.4;
const DEEPEST = 6;
const SAMPLES = 48;
const CLEAR = 26;
const NEIGHBORS = [-2, -1, 0, 1, 2];
const LEAST_GAP = 4;

const glideSeconds = (high) =>
  lerp(QUICKEST, SLOWEST, clamp(Math.log(Math.max(1, high / HOVER)) / DEEPEST));

// far out the ship falls fast, and near the ground slowly, so the land seems to grow evenly
const heightAt = (high, share) =>
  high > HOVER ? HOVER * (high / HOVER) ** (1 - share) : lerp(high, HOVER, share);

const around = (list, i) => NEIGHBORS.map((step) => list[clamp(i + step, 0, list.length - 1)]);

function hillLifts({ aimAt, radiusAt, ground }) {
  const wanted = Array.from({ length: SAMPLES + 1 }, (_, i) => {
    const share = i / SAMPLES;
    const room = CLEAR * smooth(1, 0.8, share);

    return Math.max(0, ground(aimAt(share)) + room - radiusAt(share));
  });
  const highest = wanted.map((_, i) => Math.max(...around(wanted, i)));

  return highest.map((_, i) => {
    const near = around(highest, i);
    const share = i / SAMPLES;
    const mean = near.reduce((sum, lift) => sum + lift, 0) / near.length;

    return mean * smooth(0, 0.12, share) * smooth(1, 0.92, share);
  });
}

function liftAt(lifts, share) {
  const place = clamp(share) * SAMPLES;
  const i = Math.min(SAMPLES - 1, Math.floor(place));

  return lerp(lifts[i], lifts[i + 1], place - i);
}

// `ground` gives the radius of the land or the sea in a direction from the planet's middle
export function createGlidePath({ from, velocity, pad, ground }) {
  const start = from.clone().normalize();
  const turn = new Quaternion().setFromUnitVectors(start, pad.clone().normalize());
  const high = from.length() - pad.length();
  const seconds = glideSeconds(high);
  const carried = velocity.clone().clampLength(0, Math.max(0, high) * 0.5);

  const aimAt = (share) => start.clone().applyQuaternion(new Quaternion().slerp(turn, share));
  const radiusAt = (share) => pad.length() + heightAt(high, share);
  const lifts = hillLifts({ aimAt, radiusAt, ground });

  return {
    seconds,
    end: pad.length(),

    at(time) {
      const part = clamp(time / seconds);
      const share = smooth(0, 1, part);
      const place = aimAt(share).multiplyScalar(radiusAt(share) + liftAt(lifts, share));
      place.addScaledVector(carried, Math.min(time, seconds) * (1 - part) ** 3);

      const lowest = ground(place.clone().normalize()) + LEAST_GAP;

      return part < 1 && place.length() < lowest ? place.setLength(lowest) : place;
    },

    courseAt(place) {
      const { x, y, z } = turn;
      const course = new Vector3(x, y, z).cross(place);

      return course.lengthSq() > 1e-8 * place.lengthSq() ? course.normalize() : null;
    },
  };
}
