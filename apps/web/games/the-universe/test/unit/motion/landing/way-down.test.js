import { describe, expect, it } from 'vitest';
import { Quaternion, Vector3 } from '../../../../src/vendor/three/three.module.min.js';
import { wayDown } from '../../../../src/motion/landing/way-down.js';

const QUARTER = Math.PI / 2;
const turned = (axis, angle) =>
  new Quaternion().setFromAxisAngle(new Vector3(...axis).normalize(), angle);

const TO_PLANET = turned([0, 1, 0], QUARTER);
const EYE = new Vector3(300, 40, 5000);
const LOOK = turned([1, 2, 0], 0.7);

const eyeOf = ({ from, first }) => from.clone().add(first.offset);
const seenAs = (turn) => TO_PLANET.clone().multiply(turn);

describe('the way down from the ship', () => {
  const sail = {
    rel: new Vector3(300, 30, 4970),
    quat: turned([0, 1, 0], 0.3),
    look: turned([0, 1, 0], 0.4),
    speed: 120,
  };
  const way = wayDown({ eye: EYE, turn: LOOK, toPlanet: TO_PLANET, sail });

  it('begins at the ship and at the camera, both seen from the turning planet', () => {
    expect(way.from.distanceTo(new Vector3(4970, 30, -300))).toBeLessThan(0.001);
    expect(eyeOf(way).distanceTo(new Vector3(5000, 40, -300))).toBeLessThan(0.001);
    expect(way.first.quat.angleTo(seenAs(LOOK))).toBeCloseTo(0);
    expect(way.first.look.angleTo(seenAs(sail.look))).toBeCloseTo(0);
  });

  it('keeps the heading and the speed of the ship', () => {
    const ahead = new Vector3(0, 0, 1).applyQuaternion(way.turn);

    expect(way.turn.angleTo(seenAs(sail.quat))).toBeCloseTo(0);
    expect(way.velocity.length()).toBeCloseTo(sail.speed);
    expect(way.velocity.angleTo(ahead)).toBeCloseTo(0);
  });
});

describe('the way down from the planets', () => {
  const way = wayDown({ eye: EYE, turn: LOOK, toPlanet: TO_PLANET, sail: null });
  const view = new Vector3(0, 0, -1).applyQuaternion(seenAs(LOOK));

  it('leaves the camera where it is, with the ship behind it, out of the picture', () => {
    const toShip = way.first.offset.clone().negate();

    expect(eyeOf(way).distanceTo(new Vector3(5000, 40, -300))).toBeLessThan(0.001);
    expect(way.first.quat.angleTo(seenAs(LOOK))).toBeCloseTo(0);
    expect(toShip.dot(view)).toBeLessThan(-50);
  });

  it('points the ship, still at rest, where the camera looks', () => {
    const ahead = new Vector3(0, 0, 1).applyQuaternion(way.turn);

    expect(ahead.angleTo(view)).toBeCloseTo(0);
    expect(way.velocity.length()).toBe(0);
  });
});
