import { describe, expect, it } from 'vitest';
import { STRANDED, TOSS } from '../../../../src/data/gallop-run.js';
import { addPrint, updatePrints } from '../../../../src/sim/gallop/prints.js';
import { tossAt, updateStranded } from '../../../../src/sim/gallop/stranded.js';
import { createGallopGame } from '../../../support/gallop-game.js';

describe('a print on the water', () => {
  it('falls back with the water it is on, and fades', () => {
    const gallop = { prints: [] };
    addPrint(gallop, { kind: 'ring', x: 300, y: 196 });
    updatePrints(gallop, 2);
    expect(gallop.prints[0]).toMatchObject({ x: 298, time: 1 });

    for (let i = 0; i < 60; i++) {
      updatePrints(gallop, 2);
    }

    expect(gallop.prints).toEqual([]);
  });
});

describe('the stranded', () => {
  function passElders() {
    const game = createGallopGame();
    const { gallop } = game;
    const [boat] = game.boats;
    gallop.run.beat = 1;
    let most = 0;
    for (let i = 0; i < 260; i++) {
      gallop.run.way += 2;
      updateStranded(game, gallop, boat);
      most = Math.max(most, gallop.tosses.length);
    }

    return { game, boat, most };
  }

  it('throw one basket aboard as the raft goes by, and it bursts on the deck', () => {
    const { game, boat, most } = passElders();

    expect(most).toBe(1);
    expect(game.gallop.tosses).toEqual([]);
    expect(game.loot.length).toBeGreaterThan(2);
    game.loot.forEach(({ x }) => {
      expect(x).toBeGreaterThan(boat.x);
      expect(x).toBeLessThan(boat.x + boat.width);
    });
  });

  it('has the last of them throw it up on the thatch, to be climbed for', () => {
    const game = createGallopGame();
    const { gallop } = game;
    const [boat] = game.boats;
    const last = { ...STRANDED.at(-1), at: 180, thrown: null };
    gallop.stranded = [last];
    for (let i = 0; i <= TOSS.ticks; i++) {
      updateStranded(game, gallop, boat);
    }

    expect(last.onRoof).toBe(true);
    expect(game.loot.length).toBeGreaterThan(2);
    const [roof] = boat.roofs;
    game.loot.forEach(({ x, y }) => {
      expect(x).toBeGreaterThan(roof.x);
      expect(x).toBeLessThan(roof.x + roof.width);
      expect(y).toBeLessThan(roof.y);
    });
  });

  it('swing it over the water from their hands down to the deck', () => {
    const basket = { from: 150, high: 54, to: 60 };

    expect(tossAt({ ...basket, time: 0 })).toEqual({ x: 150, rise: 54 });
    expect(tossAt({ ...basket, time: TOSS.ticks }).rise).toBeCloseTo(0);
    expect(tossAt({ ...basket, time: TOSS.ticks / 2 }).rise).toBeGreaterThan(54);
  });
});
