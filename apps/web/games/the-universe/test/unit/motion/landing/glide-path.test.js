import { describe, expect, it } from 'vitest';
import { Vector3 } from '../../../../src/vendor/three/three.module.min.js';
import { createGlidePath, HOVER } from '../../../../src/motion/landing/glide-path.js';
import { above, flat, FRAME, hilly, padOn } from '../../../support/landing-world.js';

const STILL = new Vector3();
const FROM_SPACE = above(0.5, 5000);

const pathOf = ({ from = FROM_SPACE, velocity = STILL, ground = flat }) =>
  createGlidePath({ from, velocity, pad: padOn(ground).at, ground });

function placesOn(path) {
  const count = Math.ceil(path.seconds / FRAME);

  return Array.from({ length: count + 1 }, (_, i) => path.at(i * FRAME));
}

describe('the glide down to a landing', () => {
  it.each([
    ['far out in space', FROM_SPACE],
    ['low over the trees', above(0.1, 60)],
    ['right above the site', above(0, 900)],
    ['lower than the site', above(0.06, 6)],
  ])('begins where the ship is and ends over the site from %s', (_, from) => {
    const path = pathOf({ from });

    expect(path.at(0).distanceTo(from)).toBeLessThan(0.01);
    expect(path.at(path.seconds).y).toBeCloseTo(padOn(flat).at.y + HOVER);
  });

  it('takes longer from far out, but never long', () => {
    const near = pathOf({ from: above(0.1, 60) }).seconds;
    const far = pathOf({}).seconds;

    expect(far).toBeGreaterThan(near + 1);
    expect(far).toBeLessThan(6);
  });

  it('goes on at the pace the ship had, and slows down to nothing', () => {
    const velocity = new Vector3(0, -300, 200);
    const path = pathOf({ from: above(0.4, 1200), velocity });
    const begun = path.at(FRAME).sub(path.at(0)).divideScalar(FRAME);
    const end = path.at(path.seconds).distanceTo(path.at(path.seconds - FRAME));

    expect(begun.distanceTo(velocity)).toBeLessThan(velocity.length() * 0.1);
    expect(end).toBeLessThan(0.1);
  });

  it('passes over a hill in its way, with room for the trees', () => {
    const path = pathOf({ from: above(0.35, 90), ground: hilly });
    const overHill = placesOn(path).filter((place) => hilly(place.clone().normalize()) > 1650);
    const least = Math.min(
      ...overHill.map((place) => place.length() - hilly(place.clone().normalize())),
    );

    expect(overHill.length).toBeGreaterThan(5);
    expect(least).toBeGreaterThan(18);
  });

  it('knows no course for a ship that falls straight down', () => {
    expect(pathOf({ from: above(0, 900) }).courseAt(above(0, 500))).toBeNull();
    expect(pathOf({}).courseAt(FROM_SPACE).z).toBeGreaterThan(0.8);
  });
});
