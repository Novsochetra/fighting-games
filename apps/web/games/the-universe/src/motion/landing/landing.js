import { Vector3 } from '../../vendor/three/three.module.min.js';
import { clamp, lerp, smooth } from '../../sim/core.js';
import { attitudeAt } from './attitude.js';
import { createGlidePath, HOVER } from './glide-path.js';
import { createLandingCamera } from './landing-camera.js';

const SINK_SECONDS = 2.3;
const SINK_EARLY = 0.8;
const SWING_SECONDS = 2.6;
const TURN_SECONDS = 1.6;
const FASTEST = 6000;
const GEAR_HEIGHT = 40;
const DUSTY_BELOW = 10;

function engines({ rush, part, sink }) {
  const braked = smooth(0.6, 0.9, part);

  return {
    power: lerp(0.55 + 0.45 * rush, 0.12, braked) * (1 - sink),
    hover: smooth(0.72, 0.88, part) * lerp(1, 0.6, sink),
    warp: smooth(0.5, 1, rush),
  };
}

function shipPoser({ path, turn, pad, sinkFrom }) {
  const up = pad.at.clone().normalize();
  const spare = new Vector3(0, 0, 1).applyQuaternion(pad.quat);

  return (time) => {
    const glide = path.at(time);
    const sinking = clamp((time - sinkFrom) / SINK_SECONDS);
    const sink = smooth(0, 1, sinking);

    const { ship, camera } = attitudeAt(path, { time, place: glide, spare });
    const quat = turn
      .clone()
      .slerp(ship, smooth(0, TURN_SECONDS, time))
      .slerp(pad.quat, smooth(0, 0.8, sinking));

    return { at: glide.addScaledVector(up, -HOVER * sink), quat, wanted: camera, sink };
  };
}

export function createLanding({ from, velocity, turn, pad, first, last, ground }) {
  const path = createGlidePath({ from, velocity, pad: pad.at, ground });
  const camera = createLandingCamera({ first, last, pad, ground });
  const sinkFrom = path.seconds - SINK_EARLY;
  const seconds = sinkFrom + SINK_SECONDS;
  const poseAt = shipPoser({ path, turn, pad, sinkFrom });

  let time = 0;
  let was = from.clone();
  let rush = clamp(velocity.length() / FASTEST);

  return {
    seconds,

    step(dt) {
      time = Math.min(seconds, time + dt);
      const { at, quat, wanted, sink } = poseAt(time);

      const pace = at.distanceTo(was) / Math.max(dt, 1e-3);
      rush += (clamp(pace / FASTEST) - rush) * clamp(dt * 5);
      was = at.clone();

      const high = at.length() - pad.at.length();
      const swing = clamp((time - seconds + SWING_SECONDS) / SWING_SECONDS);
      const gear = high < GEAR_HEIGHT ? 1 : 0;

      return {
        ship: { at, quat },
        engines: { ...engines({ rush, part: clamp(time / path.seconds), sink }), gear },
        camera: camera.follow({ ship: at, wanted, time, swing, dt }),
        rush,
        dust: smooth(DUSTY_BELOW, 1, high),
        isDown: time >= seconds,
      };
    },
  };
}
