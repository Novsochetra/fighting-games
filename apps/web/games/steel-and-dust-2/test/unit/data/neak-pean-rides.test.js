import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import { NP_HOIST, NP_HOIST_DRESS } from '../../../src/data/backdrops/neak-pean-hoist.js';
import { NP_WELL, NP_WELL_DRESS } from '../../../src/data/backdrops/neak-pean-well.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import {
  CONDUIT_EXIT,
  CONDUIT_EXIT_DRESS,
  POOLS_EXIT,
  POOLS_EXIT_DRESS,
} from '../../../src/data/missions/specs/25-neak-pean-exits.js';
import { rideLayout } from '../../../src/render/ride/ride-layout.js';
import { rideProgress, riderFloor } from '../../../src/sim/stage/ride-motion.js';
import { floorAt } from '../../../src/sim/stage/ride.js';
import { pngSize } from '../../support/png-size.js';

const mission = MISSIONS.find((one) => one.theme === 'neakPean');
const folder = fileURLToPath(new URL('../../../assets/backdrops/neak-pean/', import.meta.url));
const sizeOf = (name) => pngSize(`${folder}${name}.png`);
// a tide picture's row on the water's line, and how far under the raft's deck the water lies
const LINE = 6;
const DRAUGHT = 10;
// the ticks a raider gathers himself in before he leaps, and how level with the deck he is by then
const GATHERED = 8;
const LEVEL = 4;
// the rows a shake may part the hoist's wall and the Conduit by, and more
const OVERLAP = 8;

const zoneOf = (scene) => mission.zones.find((zone) => zone.scene === scene);
const middleOf = (exit) => exit.x + exit.width / 2;

function wellRide(time) {
  const { exit } = zoneOf('conduit');

  return {
    ...exit,
    time,
    length: exit.ride,
    from: { floor: floorAt(mission.terrain, middleOf(exit)) },
    to: { floor: floorAt(mission.terrain, middleOf(exit) + exit.shift) },
  };
}

function firstTickAt(share) {
  let time = 0;
  while (rideProgress(wellRide(time)) < share) {
    time++;
  }

  return time;
}

function waterRow(layer, time) {
  const { scroll } = rideLayout(wellRide(time), NP_WELL);
  const top = Math.round(scroll * layer.parallax) - layer.from - sizeOf(layer.name).height;

  return top + LINE;
}

describe('the hoist down from the Four Pools', () => {
  it('has them come aboard one fight after the other, before the sack falls', () => {
    const shares = [...POOLS_EXIT.fights, POOLS_EXIT.sack].map(({ at }) => at);

    expect(shares).toEqual([...shares].sort());
    expect(POOLS_EXIT.jams.until).toHaveLength(POOLS_EXIT.fights.length);
    POOLS_EXIT.jams.until.forEach((until, i) => {
      expect(until).toBeGreaterThan(shares[i]);
      expect(until).toBeLessThan(shares[i + 1]);
    });
  });

  it('scrolls a wall as tall as its shaft, and goes on under the top of the Conduit', () => {
    const { height } = sizeOf('ride/np-hoist-shaft');

    expect(height - NP_HOIST.shaft.height).toBe(OVERLAP);
  });

  it('has its pit and its sheer-legs under and over the middle of the deck', () => {
    const middle = middleOf(zoneOf('pools').exit) - zoneOf('pools').left;

    expect(POOLS_EXIT_DRESS.map(([offset]) => offset)).toEqual([middle, middle]);
  });
});

describe('the raft up the old well', () => {
  it('lets one diver leap aboard as he comes level', () => {
    const [{ at, ...fight }] = CONDUIT_EXIT.fights;

    expect(fight).toMatchObject({ kinds: ['diver'], from: 'ledge', first: 'left', seen: true });
    expect(CONDUIT_EXIT.jolt).toBeUndefined();

    const time = firstTickAt(at) + GATHERED;
    const { row } = NP_WELL.lurk;
    const sill = rideLayout(wellRide(time), NP_WELL).scroll - NP_WELL.shaft.height + row;
    expect(Math.abs(sill - riderFloor(wellRide(time)))).toBeLessThanOrEqual(LEVEL);
  });

  it('sends one more after him out of the water, and leaves the last third in peace', () => {
    const [first, second, ...others] = CONDUIT_EXIT.fights;
    const [held, over] = CONDUIT_EXIT.jams.until;

    expect(others).toEqual([]);
    expect(second).toMatchObject({ kinds: ['oarsman'], from: 'water', first: 'right' });
    expect(held).toBeGreaterThan(first.at);
    expect(held).toBeLessThan(second.at);
    expect(over).toBeGreaterThan(second.at);
    expect(over).toBeLessThan(2 / 3);
  });

  it('scrolls a wall exactly as tall as its shaft', () => {
    expect(sizeOf('ride/np-well-shaft').height).toBe(NP_WELL.shaft.height);
  });

  it('keeps its water right under the deck from the Conduit to the island', () => {
    const tide = NP_WELL.shaft.layers.find(({ name }) => name === 'ride/np-tide-0');
    const times = [0, 30, 60, 120, 200, 300, 400, 500, 540, CONDUIT_EXIT.ride];

    for (const time of times) {
      const under = riderFloor(wellRide(time)) + DRAUGHT;

      expect(Math.abs(waterRow(tide, time) - under), `tick ${time}`).toBeLessThanOrEqual(1);
    }
  });

  it('floats in a basin that runs under the whole of its deck', () => {
    const { exit, left } = zoneOf('conduit');
    const [from] = CONDUIT_EXIT_DRESS.find(([, piece]) => piece === 'np-well-basin');
    const to = from + sizeOf('ride/np-well-basin').width;

    expect(left + from).toBeLessThanOrEqual(exit.x);
    expect(left + to).toBeGreaterThanOrEqual(exit.x + exit.width);
  });
});

describe('the dressing at the two ends of the rides', () => {
  const art = { ...NP_HOIST_DRESS, ...NP_WELL_DRESS };

  it('names only pieces of its own, every one of them used', () => {
    const placed = [...POOLS_EXIT_DRESS, ...CONDUIT_EXIT_DRESS].map(([, piece]) => piece);

    expect(placed.sort()).toEqual(Object.keys(art).sort());
  });
});
