import { describe, expect, it } from 'vitest';
import { AIRCRAFT_SKINS } from '../../../src/art/aircraft.js';
import { COCKPIT_COLORS } from '../../../src/art/cockpits.js';
import { AIRCRAFT } from '../../../src/data/aircraft.js';
import { RAIL_COUNT } from '../../../src/data/rules.js';
import { AIRCRAFT_MODELS } from '../../../src/models/aircraft/index.js';

const isSpot = (spot) => spot.length === 3 && spot.every(Number.isFinite);

describe('the roster', () => {
  it('keeps the order online play sends, a new aircraft going last', () => {
    expect(AIRCRAFT.map(({ id }) => id)).toEqual(['hanuman', 'naga', 'rahu', 'garuda', 'hongsa']);
  });
});

describe.each(AIRCRAFT)('$name', ({ id, flight, fight, pips }) => {
  const model = AIRCRAFT_MODELS[id];

  it('has a model with every place the game asks it for', () => {
    expect(model.rails).toHaveLength(RAIL_COUNT);
    const places = [...model.rails, ...model.tips, model.gun, model.eye];
    expect(places.filter((place) => !isSpot(place))).toEqual([]);
    expect(model.plumes.length).toBeGreaterThan(0);
  });

  it('has paint and a cockpit of its own', () => {
    expect(AIRCRAFT_SKINS[id]).toBeDefined();
    expect(COCKPIT_COLORS[id]).toBeDefined();
  });

  it('has numbers a jet can fly on', () => {
    expect(flight.cruise).toBeGreaterThan(150);
    expect(flight.cruise + flight.burner).toBeLessThanOrEqual(700);
    for (const number of [...Object.values(flight), ...Object.values(fight)]) {
      expect(number).toBeGreaterThan(0);
    }

    expect(Object.values(pips).filter((pip) => pip < 1 || pip > 5)).toEqual([]);
  });
});
