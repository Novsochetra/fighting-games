import { describe, expect, it } from 'vitest';
import { skinProblems } from '../../../../packages/touch-pad/src/skin-check.js';
import { FLIGHT_STICK } from '../../src/data/skins/flight-stick.js';
import { Controls } from '../../src/input/controls.js';

const { landscape, portrait } = FLIGHT_STICK.layouts;
const keys = landscape.items.filter(({ kind }) => kind === 'button');

describe('the flight stick skin', () => {
  it('passes the touch pad’s check', () => {
    expect(skinProblems(FLIGHT_STICK)).toEqual([]);
  });

  it('has a stick and every key the game answers to, held either way up', () => {
    expect(keys.flatMap(({ inputs }) => inputs).sort()).toEqual(
      ['burner', 'fire', 'pause', 'roll', 'view'].sort(),
    );
    expect(landscape.items.filter(({ kind }) => kind === 'stick')).toHaveLength(1);
    expect(portrait.items).toEqual(landscape.items);
  });

  it('keeps a pill for what runs the game only', () => {
    expect(keys.filter(({ aspect }) => aspect !== undefined)).toEqual([]);
  });

  it('hands the game each key it presses', () => {
    const hands = new Controls({ flight: () => null, menu: () => [] });
    for (const name of ['fire', 'roll', 'view', 'pause']) {
      hands.act(name, 'touch');
    }

    expect(hands.flight(0)).toMatchObject({
      device: 'touch',
      actions: ['fire', 'roll', 'view', 'pause'],
    });
  });
});
