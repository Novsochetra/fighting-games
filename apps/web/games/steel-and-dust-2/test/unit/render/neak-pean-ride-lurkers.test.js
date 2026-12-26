import { describe, expect, it } from 'vitest';
import { NP_HOIST } from '../../../src/data/backdrops/neak-pean-hoist.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { lurkersOf } from '../../../src/render/ride/ride-lurkers.js';
import { rideProgress } from '../../../src/sim/stage/ride-motion.js';

const mission = MISSIONS.find((one) => one.theme === 'neakPean');
const { exit } = mission.zones.find((zone) => zone.scene === 'pools');

function hoistAt(time, extra) {
  const rider = { floor: 184, screenX: 0 };

  return {
    ...exit,
    time,
    length: exit.ride,
    from: rider,
    to: rider,
    fights: exit.fights,
    ...extra,
  };
}

const firstAt = (share) => {
  let time = 0;
  while (rideProgress(hoistAt(time)) < share) {
    time++;
  }

  return time;
};

describe('the raiders waiting in the galleries', () => {
  it('are not there while the galleries are still far below', () => {
    expect(lurkersOf(hoistAt(firstAt(0.2)), NP_HOIST)).toEqual([]);
  });

  it('crouch behind the sill, then stand as the cradle comes level', () => {
    const early = lurkersOf(hoistAt(firstAt(0.38)), NP_HOIST);
    const late = lurkersOf(hoistAt(firstAt(0.49)), NP_HOIST);

    expect(early.map(({ kind }) => kind)).toEqual(['oarsman', 'diver']);
    expect(early.every(({ crouch, standing }) => crouch > 0 && !standing)).toBe(true);
    expect(late.every(({ crouch, standing }) => crouch === 0 && standing)).toBe(true);
  });

  it('wait there for their turn once the first has jumped', () => {
    const boarders = [{ wait: 0 }, { wait: 9, side: 1, raider: { kind: 'diver' } }];
    const ride = hoistAt(firstAt(0.5), { fights: [], boarders });

    expect(lurkersOf(ride, NP_HOIST).map(({ kind, side }) => [kind, side])).toEqual([['diver', 1]]);
  });
});
