import { beforeEach, describe, expect, it } from 'vitest';
import { Quaternion, Vector3 } from '../../../src/vendor/three/three.module.min.js';
import { createShipView } from '../../../src/motion/ship-view.js';

const FRAME = 1 / 60;
const STILL = { x: 0, y: 0 };
const HALF_ROUND = Math.PI / 0.0042;
const BEHIND = new Quaternion();

let sail;
let view;

const ahead = () => new Vector3(0, 0, 1).applyQuaternion(sail.look);
const above = () => new Vector3(0, 1, 0).applyQuaternion(sail.look);

function follow(seconds, { aim = BEHIND, isSteering = false, look = STILL } = {}) {
  for (let time = 0; time < seconds; time += FRAME) {
    view.follow({ look, aim, isSteering, dt: FRAME });
  }
}

const drag = (look) => view.follow({ look, aim: BEHIND, isSteering: false, dt: FRAME });

beforeEach(() => {
  sail = { up: new Vector3(0, 1, 0), look: new Quaternion() };
  view = createShipView(sail);
});

describe('the camera round the ship', () => {
  it('goes to the front of the ship with a drag aside, and stays level', () => {
    drag({ x: HALF_ROUND, y: 0 });

    expect(ahead().z).toBeCloseTo(-1);
    expect(above().y).toBeCloseTo(1);
  });

  it('turns to the right with a drag to the right, and up with a drag up', () => {
    drag({ x: 100, y: 0 });
    expect(ahead().x).toBeLessThan(-0.3);

    drag({ x: 0, y: -100 });
    expect(ahead().y).toBeGreaterThan(0.3);
  });

  it.each([-5000, 5000])('never goes over the top or under the bottom (%i)', (y) => {
    drag({ x: 0, y });

    expect(Math.abs(ahead().y)).toBeGreaterThan(0.95);
    expect(above().y).toBeGreaterThan(0.1);
  });

  it('stays where it was left, as the ship turns itself to somewhere else', () => {
    drag({ x: HALF_ROUND / 2, y: 0 });
    const left = sail.look.clone();
    follow(5, { aim: new Quaternion().setFromAxisAngle(new Vector3(0, 1, 0), 2) });

    expect(sail.look.angleTo(left)).toBeCloseTo(0);
  });

  it('turns in a photo too, while time stands still', () => {
    view.follow({ look: { x: 100, y: 0 }, aim: BEHIND, isSteering: false, dt: 0 });

    expect(sail.look.angleTo(BEHIND)).toBeGreaterThan(0.3);
  });
});

describe('the way back behind the ship', () => {
  beforeEach(() => drag({ x: HALF_ROUND / 2, y: 0 }));

  it('waits a moment after a drag, and then steering calls it back', () => {
    follow(1, { isSteering: true });
    expect(sail.look.angleTo(BEHIND)).toBeCloseTo(Math.PI / 2);

    follow(3, { isSteering: true });
    expect(sail.look.angleTo(BEHIND)).toBeLessThan(0.05);
  });

  it('starts softly', () => {
    follow(1.6, { isSteering: true });

    expect(sail.look.angleTo(BEHIND)).toBeGreaterThan(1.4);
  });

  it('is at once for a ship that is boarded again', () => {
    view.reset();
    follow(1);

    expect(sail.look.angleTo(BEHIND)).toBeLessThan(0.05);
  });
});

it('chases the ship until the player looks round it', () => {
  const aim = new Quaternion().setFromAxisAngle(new Vector3(0, 1, 0), 1);
  follow(1, { aim });

  expect(sail.look.angleTo(aim)).toBeLessThan(0.05);
});

it('levels itself as the ship changes which way is up', () => {
  drag({ x: 1, y: 0 });
  sail.up.set(1, 0, 0);
  follow(4);

  expect(above().x).toBeGreaterThan(0.99);
});
