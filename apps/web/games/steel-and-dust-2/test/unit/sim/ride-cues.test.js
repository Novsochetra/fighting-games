import { describe, expect, it } from 'vitest';
import { RIDE_CUES } from '../../../src/data/phnom-banan-ride-cues.js';
import { PB_HOIST } from '../../../src/data/backdrops/phnom-banan-hoist.js';
import { DEEP_EXIT, SHRINE_EXIT } from '../../../src/data/missions/specs/26-phnom-banan-exits.js';
import { isLiveSound } from '../../../src/audio/live/live-sounds.js';
import { cueRide } from '../../../src/sim/stage/ride-cues.js';

function rideOf(exit) {
  const { art, kind, brace, ease } = exit;

  return { art, kind, brace, ease, length: exit.ride, time: 0 };
}

function listening() {
  const heard = [];
  const game = { io: { sfx: (sound) => heard.push(sound) } };

  return { game, heard };
}

// every sound of a whole ride with the tick it came on
function rideThrough(exit) {
  const { game, heard } = listening();
  const ride = rideOf(exit);
  const cues = [];
  for (ride.time = 1; ride.time <= ride.length; ride.time++) {
    cueRide(game, ride);
    cues.push(...heard.splice(0).map((sound) => ({ sound, time: ride.time })));
  }

  return cues;
}

const ticksOf = (cues, sound) => cues.filter((cue) => cue.sound === sound).map(({ time }) => time);

describe('the sounds of Phnom Banan’s rides', () => {
  it.each([SHRINE_EXIT, DEEP_EXIT])('$art names only sounds there are', ({ art }) => {
    for (const { sound } of RIDE_CUES[art]) {
      expect(isLiveSound(sound), sound).toBe(true);
    }
  });

  it('groans twice, breaks as the planks go, then wind, wings and the landing', () => {
    const cues = rideThrough(SHRINE_EXIT);

    expect(cues.map(({ sound }) => sound)).toEqual([
      'plankGroan',
      'plankGroan',
      'plankSplit',
      'fallWind',
      'fallWings',
      'rubbleLanding',
    ]);
    expect(ticksOf(cues, 'plankSplit')).toEqual([SHRINE_EXIT.brace]);
    expect(ticksOf(cues, 'rubbleLanding')).toEqual([SHRINE_EXIT.ride]);
  });

  it('slows the chain as the deck slows', () => {
    const links = ticksOf(rideThrough(DEEP_EXIT), 'hoistChain');
    const gaps = links.slice(1).map((time, i) => time - links[i]);

    expect(links.length).toBeGreaterThan(16);
    expect(gaps[5]).toBeLessThan(40);
    expect(gaps.at(-2)).toBeGreaterThan(gaps[5] * 1.5);
  });

  it('keeps to what the hoist shows: the weight, the bats, then the evening', () => {
    const cues = rideThrough(DEEP_EXIT);
    const firstBat = DEEP_EXIT.ride - PB_HOIST.show.lasts;
    const [weight] = ticksOf(cues, 'weightPass');

    expect(ticksOf(cues, 'weightPass')).toHaveLength(1);
    expect(weight).toBeGreaterThan(firstBat - 60);
    expect(weight).toBeLessThan(firstBat + 60);
    expect(ticksOf(cues, 'darkWings')[0]).toBe(firstBat);
    expect(ticksOf(cues, 'greatWing')).toHaveLength(PB_HOIST.show.great.length);
    expect(ticksOf(cues, 'eveningCalm')[0]).toBeGreaterThan(
      Math.max(...ticksOf(cues, 'greatWing')) - 90,
    );
    expect(ticksOf(cues, 'hoistStop')).toEqual([DEEP_EXIT.ride]);
  });

  it('sounds a tick once, however long raiders hold the ride on it', () => {
    const { game, heard } = listening();
    const ride = { ...rideOf(SHRINE_EXIT), time: SHRINE_EXIT.brace };

    cueRide(game, ride);
    cueRide(game, ride);

    expect(heard).toEqual(['plankSplit']);
  });

  it('leaves another road’s ride silent', () => {
    const { game, heard } = listening();

    cueRide(game, { ...rideOf(SHRINE_EXIT), art: 'raft', time: SHRINE_EXIT.brace });

    expect(heard).toEqual([]);
  });
});
