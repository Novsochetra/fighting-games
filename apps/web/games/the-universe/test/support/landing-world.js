import { Matrix4, Quaternion, Vector3 } from '../../src/vendor/three/three.module.min.js';
import { facing } from '../../src/motion/landing/attitude.js';
import { createLanding } from '../../src/motion/landing/landing.js';

export const FRAME = 1 / 60;
export const RADIUS = 1600;
export const LEGS = 2.7;

const SITE = new Vector3(0, 1, 0);
const HILL_AT = new Vector3(0, 1, -0.16).normalize();

export const flat = () => RADIUS;
export const hilly = (aim) => RADIUS + 120 * Math.exp(-((aim.angleTo(HILL_AT) / 0.05) ** 2));

export const padOn = (ground, face = new Vector3(1, 0, 0)) => ({
  at: SITE.clone().setLength(ground(SITE) + LEGS),
  quat: facing(SITE, face),
});

export function above(angle, high) {
  return new Vector3(0, Math.cos(angle), -Math.sin(angle)).multiplyScalar(RADIUS + high);
}

export function wayDown({ from, ground = flat, speed = 0, turn = new Quaternion() }) {
  const pad = padOn(ground);

  return {
    from,
    turn,
    velocity: new Vector3(0, 0, speed).applyQuaternion(turn),
    pad,
    first: {
      offset: new Vector3(0, 5.8, -34).applyQuaternion(turn),
      quat: turn.clone().multiply(new Quaternion().setFromAxisAngle(SITE, Math.PI)),
      look: turn,
    },
    last: {
      pos: pad.at.clone().add(new Vector3(6, 4, -14)),
      quat: new Quaternion().setFromAxisAngle(SITE, 2.8),
    },
    ground,
  };
}

export function framesOf(way) {
  const landing = createLanding(way);
  const frames = [];

  while (!frames.at(-1)?.isDown && frames.length < 1200) {
    frames.push(landing.step(FRAME));
  }

  return frames;
}

const toward = (from, to) =>
  new Quaternion().setFromRotationMatrix(new Matrix4().lookAt(to, from, new Vector3(1, 0, 0)));

const FROM_SPACE = above(0.5, 5000);
export const WAYS_DOWN = [
  ['far out in space', wayDown({ from: FROM_SPACE, turn: toward(FROM_SPACE, new Vector3()) })],
  ['space, turned away', wayDown({ from: FROM_SPACE, speed: 900 })],
  ['low over a hill', wayDown({ from: above(0.35, 90), ground: hilly, speed: 60 })],
  ['right above the site', wayDown({ from: above(0, 900) })],
];
