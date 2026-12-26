import { describe, expect, it } from 'vitest';
import { Astronaut } from '../../src/view/astronaut.js';
import { suitVertex } from '../../src/view/suit/look.js';
import { Vector3 } from '../../src/vendor/three/three.module.min.js';
import { LEG_POSE, posedLegs } from '../support/posed-legs.js';

const FRAME = 1 / 60;
const UP = new Vector3(0, 1, 0);
const FOOT = new Vector3(0, 0, 0);
const AHEAD = new Vector3(0, 0, 1);
const DOWN = new Vector3(0, -1, 0);
const LEAST_ROOM = 0.03;

function heroAfter({ speed, seconds }) {
  const hero = new Astronaut({}, {});
  hero.face.copy(AHEAD);

  for (let time = 0; time < seconds; time += FRAME) {
    hero.pose(FRAME, FOOT, UP, speed, AHEAD, false, 0, 1, time);
  }

  return hero;
}

function flamesOf({ jets }) {
  const { uReach, uPower } = jets.material.uniforms;
  const widths = uReach.value.x + uReach.value.y * uPower.value;

  return jets.group.children.map(({ position, quaternion, scale, geometry }) => ({
    from: position,
    along: DOWN.clone().applyQuaternion(quaternion),
    wide: scale.x * geometry.parameters.radiusTop,
    end: scale.x * geometry.parameters.radiusBottom,
    long: scale.y * widths,
  }));
}

function roomBeside({ from, along, wide, end, long }, point) {
  const away = new Vector3(...point).sub(from);
  const far = away.dot(along);

  if (far < 0 || far > long) {
    return Infinity;
  }

  return away.addScaledVector(along, -far).length() - (wide + ((end - wide) * far) / long);
}

function leastRoom(hero) {
  if (!hero.jets.group.visible) {
    return Infinity;
  }

  const legs = posedLegs(hero.anim.array);

  return Math.min(
    ...flamesOf(hero).map((flame) =>
      legs.reduce((least, point) => Math.min(least, roomBeside(flame, point)), Infinity),
    ),
  );
}

function leastRoomInTheAir(hero, { speed, thrust, seconds }) {
  let least = Infinity;

  for (let time = 0; time < seconds; time += FRAME) {
    hero.pose(FRAME, FOOT, UP, speed, AHEAD, true, thrust, 1, time);
    least = Math.min(least, leastRoom(hero));
  }

  return least;
}

describe('the jets and the legs of the astronaut', () => {
  it('are tested in the pose the suit is drawn in', () => {
    LEG_POSE.forEach((line) => expect(suitVertex.vertex).toContain(line));
  });

  it.each([0.12, 0.42, 1])('leave the legs unburnt in steady flight at thrust %d', (thrust) => {
    const room = leastRoomInTheAir(heroAfter({ speed: 0, seconds: 0 }), {
      speed: 14,
      thrust,
      seconds: 1.5,
    });

    expect(room).toBeGreaterThan(LEAST_ROOM);
    expect(room).toBeLessThan(1);
  });

  it.each([0.9, 0.97, 1.04, 1.11, 1.18, 1.25])(
    'leave the legs unburnt when a run of %d seconds turns into flight',
    (seconds) => {
      const hero = heroAfter({ speed: 12, seconds });
      const room = leastRoomInTheAir(hero, { speed: 12, thrust: 1, seconds: 0.5 });

      expect(room).toBeGreaterThan(LEAST_ROOM);
      expect(room).toBeLessThan(1);
    },
  );

  it('light at once when the astronaut takes off from standing', () => {
    const hero = heroAfter({ speed: 0, seconds: 0.2 });
    hero.pose(FRAME, FOOT, UP, 0, AHEAD, true, 1, 1, 0);

    expect(hero.jets.group.visible).toBe(true);
    expect(hero.jets.material.uniforms.uPower.value).toBeCloseTo(1);
  });
});
