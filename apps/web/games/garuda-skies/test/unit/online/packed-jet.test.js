import { describe, expect, it } from 'vitest';
import { packJet, unpackJet } from '../../../src/online/packed-jet.js';
import { seatAt } from '../../support/pilots.js';

function busySeat() {
  const seat = seatAt(1, { x: 12345.67, y: 812.34, z: -4321.09, heading: 2.5 });
  Object.assign(seat.jet, { pitch: -0.3, bank: 1.1, speed: 301.25, turnRate: -0.42, burner: 0.9 });
  Object.assign(seat.jet, { rollLeft: 0.6, rollSide: -1 });
  Object.assign(seat, { hull: seat.aircraft.fight.hull / 4, shield: 1 });
  seat.gun.firing = true;

  return seat;
}

describe('a jet on the wire', () => {
  it('comes back as it left, to what the eye can tell', () => {
    const seat = busySeat();
    const state = unpackJet(JSON.parse(JSON.stringify(packJet(seat))));

    for (const name of ['x', 'y', 'z', 'speed']) {
      expect(state[name]).toBeCloseTo(seat.jet[name], 0);
    }

    for (const name of ['heading', 'pitch', 'bank', 'turnRate', 'burner', 'rollLeft']) {
      expect(state[name]).toBeCloseTo(seat.jet[name], 2);
    }

    expect(state).toMatchObject({ rollSide: -1, hull: 0.25 });
    expect(state).toMatchObject({ alive: true, shield: true, firing: true });
  });

  it('says a fallen, unshielded, silent jet is all three', () => {
    const seat = seatAt(1);
    Object.assign(seat, { alive: false, shield: 0, hull: 0 });

    expect(unpackJet(packJet(seat))).toMatchObject({ alive: false, shield: false, firing: false });
  });

  it('fits the live service’s limit of sixteen numbers', () => {
    expect(packJet(busySeat()).length).toBeLessThanOrEqual(16);
  });

  it.each([
    ['nothing', undefined],
    ['too few numbers', [1, 2, 3]],
    ['a word', Array(12).fill('1')],
    ['a number that is none', [...Array(11).fill(0), Number.NaN]],
  ])('refuses %s', (_name, numbers) => {
    expect(unpackJet(numbers)).toBeNull();
  });

  it('keeps wild numbers from another page in bounds', () => {
    const state = unpackJet([0, 1e9, 0, 0, 9, 9, 1e9, 99, 9, 9, 9, 1]);

    expect(state).toMatchObject({ y: 4000, pitch: 1.5, bank: 1.6, speed: 700, turnRate: 2 });
    expect(state).toMatchObject({ burner: 1, rollLeft: 1, hull: 1 });
  });
});
