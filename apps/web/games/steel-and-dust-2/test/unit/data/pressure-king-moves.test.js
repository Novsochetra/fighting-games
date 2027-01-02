import { describe, expect, it } from 'vitest';
import { ENEMY_ATLAS } from '../../../src/data/enemies/atlas/index.js';
import { PRESSURE_KING_KIT } from '../../../src/data/enemies/boss-kits/pressure-king.js';
import { ENEMY_MOVES } from '../../../src/data/enemies/enemy-moves.js';
import { ENEMY_SPRITES } from '../../../src/data/enemies/enemy-sprites.js';
import { ENEMY_TYPES } from '../../../src/data/enemies/enemy-types.js';
import { PRESSURE_KING_MOVES } from '../../../src/data/enemies/moves/pressure-king-moves.js';
import {
  BOMBS,
  BOMBS_AT,
  CLAW_AT,
  CRUSHER,
  DRILL,
  FLOOD,
  OPEN,
  PRESSURE,
  SPENT,
  STEAM_AT,
  WAKE,
} from '../../../src/data/enemies/pressure-king-beats.js';
import { kingSpots } from '../../../src/data/enemies/pressure-king-spots.js';
import { FX_SPRITES } from '../../../src/data/fx-sprites.js';
import { moveLength } from '../../../src/data/moves/define-move.js';

const LEAST_SIGN = 30;
const HALF_OF_A_HERO = 6;
const HERO_RUNS = 2.5;
const SCREEN = 384;
const POSES = {
  ...{ idle: 2, walk: 2, harpoon: 2, claw: 2, drill: 3 },
  ...{ bombs: 1, pressure: 1, hurt: 1, ko: 2, asleep: 1 },
};
const { phaseTwo, ultimate } = PRESSURE_KING_KIT;
const skills = PRESSURE_KING_KIT.skills.map(({ move }) => move);

describe('the moves of the Pressure King', () => {
  it('show a sign of half a second and more before anything can hurt, when he is roused too', () => {
    for (const name of [...skills, ...Object.values(phaseTwo.swaps), ultimate.move]) {
      const { startup } = PRESSURE_KING_MOVES[name];
      expect(startup / phaseTwo.pace, name).toBeGreaterThanOrEqual(LEAST_SIGN);
    }

    expect(FLOOD.warn).toBeGreaterThanOrEqual(LEAST_SIGN);
    expect(BOMBS.flies + BOMBS.fuse).toBeGreaterThan(LEAST_SIGN * 2);
  });

  it('leave room and time to get out of the way of each', () => {
    const offTheMark = (CLAW_AT.half + HALF_OF_A_HERO) / HERO_RUNS;
    expect(CRUSHER.falls / phaseTwo.pace).toBeGreaterThan(offTheMark * 2);

    const between = BOMBS_AT.apart - BOMBS_AT.half * 2;
    expect(between).toBeGreaterThan(HALF_OF_A_HERO * 4);

    const ontoOneThatIsDone = (STEAM_AT.half + HALF_OF_A_HERO) / HERO_RUNS;
    expect(PRESSURE.soon - PRESSURE.blows).toBeGreaterThan(ontoOneThatIsDone);
    expect(STEAM_AT.half * 2).toBeLessThan(SCREEN / STEAM_AT.joints);
  });

  it('give him up for a while after the two that cost him most', () => {
    expect(PRESSURE_KING_MOVES.kingDrillRun.then).toBe('kingStuck');
    expect(PRESSURE_KING_MOVES.kingFlood.then).toBe('kingSpent');
    expect(OPEN.shuts - OPEN.opens).toBeGreaterThan(80);
    expect(SPENT.shuts).toBeGreaterThan(OPEN.shuts);
    expect(CRUSHER.over - CRUSHER.lands).toBeGreaterThan(40);
    expect(DRILL.over - DRILL.goes).toBe(DRILL.bound * DRILL.bounds + 1);
  });

  it('never strike by themselves, and none of them can be thrown out of its course', () => {
    for (const [name, move] of Object.entries(PRESSURE_KING_MOVES)) {
      expect(move, name).toMatchObject({ damage: 0, hitbox: null, armor: true });
      const lasts = Math.max(...move.acts.map(({ at = 0, over }) => at + over));
      expect(moveLength(move), name).toBeGreaterThan(lasts);
    }
  });

  it('are all in his kit, each reached from another', () => {
    const { greeting, waits, turns, walks } = PRESSURE_KING_KIT;
    const named = [
      ...[greeting, waits, turns, walks, phaseTwo.opener, ultimate.move, ...skills],
      ...[...Object.values(phaseTwo.swaps), 'kingStuck', 'kingStruck', 'kingSpent'],
    ];
    expect(named.sort()).toEqual(Object.keys(PRESSURE_KING_MOVES).sort());
    named.forEach((name) => expect(ENEMY_MOVES[name], name).toBe(PRESSURE_KING_MOVES[name]));
  });
});

describe('the Pressure King', () => {
  it('has every pose on his sheet, in the packed one too, with his window and lamps told', () => {
    const { strips } = ENEMY_SPRITES[ENEMY_TYPES.pressureKing.sprite];
    for (const [strip, frames] of Object.entries(POSES)) {
      expect(strips[strip]?.frames, strip).toBe(frames);
      for (let i = 0; i < frames; i++) {
        expect(kingSpots([strip, i]).window, `${strip} ${i}`).toHaveLength(2);
      }
    }

    expect(ENEMY_ATLAS.pressureKing).toBeTruthy();
  });

  it('wakes in four seconds', () => {
    expect(WAKE.over).toBeLessThanOrEqual(240);
    expect(WAKE.named).toBeLessThan(WAKE.over);
  });

  it('has his painted pieces among the effects', () => {
    const pieces = ['Harpoon', 'Cable', 'Bomb', 'Pilot', 'Bubble', 'Plate', 'Moss'];
    pieces.forEach((piece) => expect(FX_SPRITES[`king${piece}`], piece).toBeTruthy());
  });
});
