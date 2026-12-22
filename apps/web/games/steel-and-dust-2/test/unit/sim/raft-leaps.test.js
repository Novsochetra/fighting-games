import { describe, expect, it } from 'vitest';
import { BOAT } from '../../../src/data/boats.js';
import { GROUND_Y } from '../../../src/config.js';
import { hopTimes } from '../../../src/sim/brains/enemy/hop.js';
import { planLeap } from '../../../src/sim/brains/enemy/leap.js';

const AIRBORNE = hopTimes(0).land;
const raft = (x, more) => ({ x, y: GROUND_Y, width: 104, kind: 'spRaft', ...more });
const canoe = (x, state) => ({ ...raft(x), kind: 'spCanoe', width: 72, raiders: [{}], state });

const lakeWith = (...platforms) => ({
  heights: new Int16Array(900).fill(330),
  platforms,
  water: [{ from: 0, to: 900, level: 196, lake: true }],
});

const raider = (x, facing) => ({ x, y: GROUND_Y, facing, walkDirection: 1, state: 'walk' });

describe("a raider's leap after a raft on its rope", () => {
  it('comes down on it, however far it has sailed on meanwhile', () => {
    const [own, ahead] = [raft(100), raft(240)];
    const x = own.x + own.width - 4;
    const spot = planLeap(lakeWith(own, ahead), raider(x, 1), 400);
    const sailed = BOAT.speed * (1 + BOAT.surge) * AIRBORNE;

    expect(spot).toBeGreaterThan(ahead.x + sailed);
  });

  it('waits until the raft is near enough to catch', () => {
    const [own, ahead] = [canoe(100, 'racing'), raft(236)];

    expect(planLeap(lakeWith(own, ahead), raider(168, 1), 400)).toBeNull();
    expect(planLeap(lakeWith({ ...own, x: 120 }, ahead), raider(188, 1), 400)).not.toBeNull();
  });

  it('needs no more than the edge of one that sails toward him', () => {
    expect(planLeap(lakeWith(raft(100), raft(250)), raider(254, -1), 0)).toBe(194);
  });

  it('is never for a canoe on its way out', () => {
    const own = canoe(100, 'racing');
    const spotOver = (state) => planLeap(lakeWith(own, canoe(200, state)), raider(168, 1), 400);

    expect(spotOver('docked')).not.toBeNull();
    expect(spotOver('leaving')).toBeNull();
  });
});
