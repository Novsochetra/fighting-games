import { describe, expect, it } from 'vitest';
import { planetInfo } from '../../../../src/hud/inspect/planet-info.js';

const EARTH = {
  name: 'Ulbath',
  kind: 'rock',
  T: 288.15,
  press: 1,
  sea: 0,
  oceanShare: 0.7,
  magma: 0,
  ice: 0.1,
  green: 0.4,
  stage: 4,
  mass: 1,
  g: 1,
  age: 4500,
  plantKinds: 12,
  animalKinds: 30,
};
const infoOf = (change, family = { moons: 0 }) => planetInfo({ ...EARTH, ...change }, family);
const factOf = ({ facts }, name) => facts.find((fact) => fact.name === name)?.value;

describe('the facts of a planet', () => {
  it('tells a living world by its heat, sea, life and species', () => {
    const info = infoOf({});

    expect(info).toMatchObject({
      title: 'Ulbath',
      kind: 'Green world',
      story: 'Animals live here.',
    });
    expect(factOf(info, 'Heat')).toBe('15 °C');
    expect(factOf(info, 'Ocean')).toBe('70%');
    expect(factOf(info, 'Animal species')).toBe('30');
    expect(factOf(info, 'Age')).toBe('4.5 billion years');
  });

  it.each([
    [{ magma: 0.5 }, 'World of lava'],
    [{ ice: 0.9 }, 'World of ice'],
    [{ green: 0, oceanShare: 0.95 }, 'World of water'],
    [{ green: 0 }, 'World with seas'],
    [{ green: 0, sea: -50, press: 0 }, 'Bare rock'],
    [{ green: 0, sea: -50 }, 'Desert world'],
  ])('names a world by its look: %o', (change, kind) => {
    expect(infoOf(change).kind).toBe(kind);
  });

  it('counts no ocean once the sea has boiled, and no species where none live', () => {
    const info = infoOf({ T: 700, plantKinds: 0, animalKinds: 0, stage: 0 });

    expect(factOf(info, 'Ocean')).toBe('0%');
    expect(factOf(info, 'Plant species')).toBeUndefined();
  });

  it('says a gas giant has moons and no ground, and a moon whose it is', () => {
    const giant = infoOf({ kind: 'gas' }, { moons: 2 });

    expect(factOf(giant, 'Moons')).toBe('2');
    expect(factOf(giant, 'Ground')).toBe('None to land on');
    expect(infoOf({}, { host: { name: 'Ixdomir' } }).kind).toBe('Green world, moon of Ixdomir');
  });
});
