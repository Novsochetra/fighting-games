import { describe, expect, it, vi } from 'vitest';

import { createMemory, drive, keepAlive } from '../../../../dev/tour/src/autopilot/drive.js';
import {
  rideShown,
  seekAlong,
  seekRide,
  shownX,
} from '../../../../dev/tour/src/timeline/ride-preview.js';
import { rideStretches } from '../../../../dev/tour/src/timeline/road.js';
import { MISSIONS, missionAt } from '../../../../src/data/missions/index.js';
import { isRiding } from '../../../../src/sim/stage/exits.js';
import { startPlay } from '../../../../src/sim/stage/flow.js';
import { rideProgress } from '../../../../src/sim/stage/ride-motion.js';
import { tick } from '../../../../src/sim/tick.js';
import { createScenarioGame } from '../../../support/game-driver.js';

const TA_PROHM = 14;
const FALL = 0;
const LIFT = 1;

const RIDES = MISSIONS.flatMap((mission, index) =>
  rideStretches(mission).map(({ zone }) => [mission.name, mission.zones[zone].label, index, zone]),
);

function playing(mission) {
  const game = createScenarioGame('moss', mission);
  startPlay(game);

  return { game, mission: missionAt(mission) };
}

describe('a ride previewed from the tour timeline', () => {
  it.each(RIDES)('%s: shows the ride out of %s halfway', (_name, _label, index, zone) => {
    const { game, mission } = playing(index);
    seekRide(game, mission, { zone, share: 0.5 });

    expect(rideShown(game).zone).toBe(zone);
    expect(rideShown(game).share).toBeCloseTo(0.5, 1);
    expect(game.stage.exit.art).toBe(mission.zones[zone].exit.art);
  });

  it('shows the spot the timeline was pressed at', () => {
    const { game, mission } = playing(TA_PROHM);
    seekAlong(game, mission, 2700);

    expect(shownX(game, mission)).toBeCloseTo(2700, 0);
  });

  it('goes back and forth along a ride and out of it', () => {
    const { game, mission } = playing(TA_PROHM);
    seekRide(game, mission, { zone: LIFT, share: 0.8 });
    seekRide(game, mission, { zone: FALL, share: 0.6 });
    seekRide(game, mission, { zone: FALL, share: 0.1 });

    expect(rideShown(game)).toEqual({ zone: FALL, share: 0.1 });
    expect(game.player.airborne).toBe(false);

    seekAlong(game, mission, 500);

    expect(rideShown(game)).toBeNull();
    expect(shownX(game, mission)).toBe(500);
  });

  it('still shows the ride after the one tick a paused tour draws it with', () => {
    const { game, mission } = playing(TA_PROHM);
    seekRide(game, mission, { zone: LIFT, share: 1 });
    tick(game);

    expect(isRiding(game)).toBe(true);
  });

  it('plays none of the sounds of the ticks it skips, and all those after', () => {
    const { game, mission } = playing(TA_PROHM);
    const sfx = vi.fn();
    game.io = { ...game.io, sfx };
    seekRide(game, mission, { zone: FALL, share: 0.9 });
    const skipped = sfx.mock.calls.map(([key]) => key);

    while (isRiding(game)) {
      tick(game);
    }

    expect(skipped).not.toContain('break');
    expect(sfx).toHaveBeenCalledWith('heavy');
  });

  it.each([FALL, LIFT])('plays on from ride %i into the zone ahead', (zone) => {
    const { game, mission } = playing(TA_PROHM);
    seekRide(game, mission, { zone, share: 0.7 });
    const memory = createMemory();

    for (let i = 0; i < 900; i++) {
      keepAlive(game);
      drive(game, memory, { quickFights: true });
      tick(game);
    }

    const landing = mission.zones[zone + 1].left;
    expect(game.stage.zoneIndex).toBeGreaterThan(zone);
    expect(game.player.x).toBeGreaterThan(landing + 80);
  });
});

describe('a ride that raiders come aboard, previewed', () => {
  const index = MISSIONS.findIndex(({ zones }) => zones.some(({ exit }) => exit?.fights));
  const zone = MISSIONS[index].zones.findIndex(({ exit }) => exit?.fights);

  it('is shown at the spot asked for with nobody aboard, the fights further on still to come', () => {
    const { game, mission } = playing(index);
    const { fights } = mission.zones[zone].exit;
    seekRide(game, mission, { zone, share: 0.45 });

    expect(rideShown(game).share).toBeCloseTo(0.45, 1);
    expect(game.fighters.filter((fighter) => fighter.onRide)).toEqual([]);

    const due = fights.filter(({ at }) => at > rideProgress(game.stage.exit));
    expect(due.length).toBeGreaterThan(0);
    // a partial match: a fight whose raiders are seen waiting is handed them as the ride is laid out
    expect(game.stage.exit.fights).toMatchObject(due);

    seekRide(game, mission, { zone, share: 0.95 });
    expect(game.stage.exit.fights).toEqual([]);
  });

  it('plays on: the autopilot beats the raiders and the lift comes to its top', () => {
    const { game, mission } = playing(index);
    const memory = createMemory();
    seekRide(game, mission, { zone, share: 0.1 });

    for (let i = 0; i < 6000 && isRiding(game); i++) {
      keepAlive(game);
      drive(game, memory, { quickFights: false });
      tick(game);
    }

    expect(isRiding(game)).toBe(false);
    expect(game.stage.zoneIndex).toBe(zone + 1);
  });
});
