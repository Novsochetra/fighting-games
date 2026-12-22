import { describe, expect, it } from 'vitest';
import { orderFrom } from '../../../src/sim/orders.js';
import { openSkies, seatAt } from '../../support/pilots.js';

const EAST = Math.PI / 2;
const HANDS = { x: 0, y: 0, burner: false, isSteered: true };
const SETTINGS = { steering: 'normal', invert: false };

function order(controls, { view = 'chase', aim, settings = SETTINGS, heading = 0 } = {}) {
  const you = seatAt(1, { heading });

  return orderFrom(
    { ...HANDS, ...controls },
    {
      match: openSkies([you]),
      you,
      view,
      aim: aim ?? { x: 0, y: 0 },
      settings,
      home: { heading, height: 400 },
    },
  );
}

describe('seen from above, the jet flies toward the cursor', () => {
  it.each([
    ['north of a jet heading east', EAST, { x: 0, y: 1 }, -1],
    ['south of a jet heading east', EAST, { x: 0, y: -1 }, 1],
    ['east of a jet heading north', 0, { x: 1, y: 0 }, 1],
    ['west of a jet heading north', 0, { x: -1, y: 0 }, -1],
  ])('turns for a cursor %s', (_name, heading, aim, side) => {
    expect(order({}, { view: 'top', aim, heading }).turn).toBe(side);
  });

  it('flies straight when the cursor sits on the jet, and minds its own height', () => {
    const still = order({ y: 1 }, { view: 'top', heading: EAST });

    expect(still.turn).toBe(0);
    expect(Math.abs(still.pitch)).toBeLessThan(0.1);
  });
});

describe.each(['chase', 'cockpit'])('from the %s view, the cursor’s offset steers', (view) => {
  it.each([0, EAST, 4])('turns and climbs by the offset whatever the heading %f', (heading) => {
    const command = order({ x: 0.8, y: -0.8 }, { view, heading });

    expect(command.turn).toBeGreaterThan(0.6);
    expect(command.pitch).toBeLessThan(-0.6);
  });

  it('does nothing at the centre and a touch off it', () => {
    const command = order({ x: 0.04, y: -0.04 }, { view });

    expect([Math.abs(command.turn), Math.abs(command.pitch)]).toEqual([0, 0]);
  });
});

describe('the flying settings', () => {
  it('climbs on a pull when inverted', () => {
    const settings = { ...SETTINGS, invert: true };

    expect(order({ y: -0.8 }, { settings }).pitch).toBeGreaterThan(0.6);
  });

  it('turns harder on sharp steering than on soft', () => {
    const turnAt = (steering) => order({ x: 0.5 }, { settings: { ...SETTINGS, steering } }).turn;

    expect(turnAt('sharp')).toBeGreaterThan(turnAt('normal'));
    expect(turnAt('normal')).toBeGreaterThan(turnAt('soft'));
  });

  it('flies itself until the player first steers, but still boosts', () => {
    const command = order({ isSteered: false, x: 1, burner: true });

    expect(Math.abs(command.turn)).toBeLessThanOrEqual(0.5);
    expect(command.burner).toBe(true);
  });
});
