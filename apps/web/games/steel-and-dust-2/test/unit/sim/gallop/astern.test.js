import { describe, expect, it } from 'vitest';
import { fallAstern } from '../../../../src/sim/gallop/astern.js';

const raft = { x: 1000, y: 184, width: 192 };

describe('what lies in the lake', () => {
  it('stays where it is as the raft is drawn on, and what is on the raft goes with it', () => {
    const wreck = { x: 900, y: 178, state: 'sinking', raiders: [] };
    const docked = { x: 905, y: 178, state: 'docked', raiders: [] };
    const overboard = { x: 980, y: 200, state: 'ko' };
    const onDeck = { x: 1040, y: 184, state: 'ko' };
    const swimmer = { x: 960, y: 200, state: 'walk' };
    const splash = { x: 970, y: 199 };
    const oar = { kind: 'gear', x: 940, y: 196, landed: true };
    const laid = { kind: 'gear', x: 1060, y: 184, landed: true };

    const game = {
      boats: [raft, wreck, docked],
      fighters: [overboard, onDeck, swimmer],
      summons: [splash, { x: 1050, y: 170 }, { x: 12 }],
      effects: [oar, laid, { kind: 'ring', x: 990, y: 200 }],
    };
    fallAstern(game, raft, 2);

    expect([wreck.x, overboard.x, splash.x]).toEqual([898, 978, 968]);
    expect([docked.x, onDeck.x, swimmer.x]).toEqual([905, 1040, 960]);
    expect(game.summons.map(({ x }) => x)).toEqual([968, 1050, 12]);
    expect(game.effects.map(({ x }) => x)).toEqual([938, 1060, 990]);
    expect([oar.afloat, laid.afloat]).toEqual([true, undefined]);
    expect(raft.x).toBe(1000);
  });
});
