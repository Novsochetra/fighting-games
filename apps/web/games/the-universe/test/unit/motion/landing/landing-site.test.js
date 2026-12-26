import { describe, expect, it } from 'vitest';
import { Vector3 } from '../../../../src/vendor/three/three.module.min.js';
import {
  chooseSite,
  glideRoom,
  siteReach,
  sitesAhead,
} from '../../../../src/motion/landing/landing-site.js';

const UP = new Vector3(0, 1, 0);
const AHEAD = new Vector3(0, 0, 1);
const LOW = 0.04;
const FAR_OUT = 3;

const away = (angle) => new Vector3(0, Math.cos(angle), Math.sin(angle));
const liking = (favorite) => (aim) => (aim === favorite ? 2 : 0);

describe('the place to land', () => {
  const near = away(0.1);
  const far = away(1);

  it('is near a ship that is low, however good a far one is', () => {
    const choose = (high) => chooseSite([near, far], { up: UP, high, rate: liking(far) });

    expect(choose(LOW)).toBe(near);
    expect(choose(FAR_OUT)).toBe(far);
  });

  it('is far off when only water is near', () => {
    const rate = (aim) => (aim === near ? -2 : 0.2);

    expect(chooseSite([near, far], { up: UP, high: LOW, rate })).toBe(far);
  });

  it('is right below when nothing else is there', () => {
    expect(chooseSite([], { up: UP, high: LOW, rate: () => 0 }).angleTo(UP)).toBeCloseTo(0);
  });

  it('can be chosen from more land the higher the ship is', () => {
    expect(siteReach(LOW)).toBeLessThan(0.3);
    expect(siteReach(0.5)).toBeGreaterThan(siteReach(LOW));
    expect(siteReach(FAR_OUT)).toBeGreaterThan(1.3);
  });

  it.each([LOW, FAR_OUT])('leaves room to glide from a height of %d', (high) => {
    const room = glideRoom(UP, high);

    expect(room(UP)).toBeLessThan(-1.5);
    expect(room(away(0.5))).toBeCloseTo(0);
  });

  it('is looked for ahead of the ship, within its reach', () => {
    const sites = sitesAhead({ up: UP, ahead: AHEAD, high: LOW });

    expect(sites.length).toBeGreaterThan(8);
    sites.forEach((site) => {
      expect(site.z).toBeGreaterThan(0);
      expect(site.angleTo(UP)).toBeLessThan(siteReach(LOW));
    });
  });

  it('is not looked for ahead when the ship points straight down', () => {
    expect(sitesAhead({ up: UP, ahead: UP.clone().negate(), high: FAR_OUT })).toEqual([]);
  });
});
