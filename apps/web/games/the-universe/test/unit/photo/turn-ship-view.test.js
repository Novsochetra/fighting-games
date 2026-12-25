import { describe, expect, it } from 'vitest';
import { Quaternion, Vector3 } from '../../../src/vendor/three/three.module.min.js';
import { turnShipView } from '../../../src/photo/turn-ship-view.js';

const aheadAfter = (drag) => {
  const sail = { up: new Vector3(0, 1, 0), look: new Quaternion() };
  turnShipView(sail, drag);

  return new Vector3(0, 0, 1).applyQuaternion(sail.look);
};

describe('the view round a ship in a photo', () => {
  it('goes aside with a drag aside, and keeps the horizon level', () => {
    const ahead = aheadAfter({ x: 100, y: 0 });

    expect(ahead.x).toBeLessThan(-0.3);
    expect(ahead.y).toBeCloseTo(0);
  });

  it('goes up with a drag up', () => {
    expect(aheadAfter({ x: 0, y: -100 }).y).toBeGreaterThan(0.3);
  });
});
