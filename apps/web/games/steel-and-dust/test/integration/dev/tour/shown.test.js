import { describe, expect, it } from 'vitest';

import { seekAlong, seekRide } from '../../../../dev/tour/src/timeline/ride-preview.js';
import { rideStretches } from '../../../../dev/tour/src/timeline/road.js';
import { sliceShown, whereShown } from '../../../../dev/tour/src/timeline/shown.js';
import { missionAt } from '../../../../src/data/missions/index.js';
import { openExit } from '../../../../src/sim/stage/exits.js';
import { startPlay } from '../../../../src/sim/stage/flow.js';
import { riderDrift } from '../../../../src/sim/stage/ride-motion.js';
import { createScenarioGame } from '../../../support/game-driver.js';

const TA_PROHM = 14;
const LIFT = 1;
const VIEW = 384;

function playing() {
  const game = createScenarioGame('moss', TA_PROHM);
  startPlay(game);

  return { game, mission: missionAt(TA_PROHM) };
}

describe('what the tour timeline shows of the game', () => {
  it('names the zone and lays the frame at the camera on the road', () => {
    const { game, mission } = playing();
    seekAlong(game, mission, 2000);
    const { at, from } = sliceShown(game, mission);

    expect(whereShown(game, mission)).toBe('Root Tunnels · x 2000');
    expect(at).toBe(Math.round(game.camera.x) + from);
  });

  it('lays the last screen of a zone up to its edge while its lift waits', () => {
    const { game, mission } = playing();
    const zone = mission.zones[LIFT];
    seekAlong(game, mission, zone.exit.x);
    game.camera.x = zone.exit.fromCameraX;
    openExit(game, zone);
    const { at, width } = sliceShown(game, mission);

    expect(at + width).toBe(zone.right);
  });

  it('names the ride and lays the riders on its stretch, not on the zone ahead', () => {
    const { game, mission } = playing();
    seekRide(game, mission, { zone: LIFT, share: 0.5 });
    const stretch = rideStretches(mission).find(({ zone }) => zone === LIFT);
    const { at, from, width } = sliceShown(game, mission);
    const { exit } = game.stage;
    const ridersX = exit.to.screenX + riderDrift(exit);

    expect(whereShown(game, mission)).toBe('Lift up to Gallery Roof · 50%');
    expect(at).toBeGreaterThanOrEqual(stretch.from);
    expect(at + width).toBeLessThanOrEqual(stretch.to);
    expect(ridersX).toBeGreaterThan(from);
    expect(ridersX).toBeLessThan(from + width);
    expect(from + width).toBeLessThanOrEqual(VIEW);
  });
});
