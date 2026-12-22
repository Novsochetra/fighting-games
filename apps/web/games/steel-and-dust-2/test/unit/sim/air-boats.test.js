import { describe, expect, it } from 'vitest';
import { airBoatUnder } from '../../../src/sim/hazards/air-boats.js';

const ferry = { kind: 'pdFerry', x: 100, y: 184, width: 112 };
const longboat = { kind: 'longboat', x: 300, y: 184, width: 168 };
const game = { boats: [longboat, ferry] };
const standing = (x) => ({ x, y: 184, airborne: false, state: 'idle' });

describe('a boat that takes a jump along', () => {
  it('is the rope ferry, for whoever stands on her deck', () => {
    expect(airBoatUnder(game, standing(150))).toBe(ferry);
  });

  it('is no other boat, and none for who stands ashore or is in the air already', () => {
    expect(airBoatUnder(game, standing(350))).toBeNull();
    expect(airBoatUnder(game, standing(60))).toBeNull();
    expect(airBoatUnder(game, { ...standing(150), airborne: true })).toBeNull();
  });

  it('is missing on a road without boats', () => {
    expect(airBoatUnder({}, standing(150))).toBeNull();
  });
});
