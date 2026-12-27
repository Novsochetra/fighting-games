import { describe, expect, it } from 'vitest';
import { KRUT_KIT } from '../../../src/data/enemies/boss-kits/krut.js';
import { ENEMY_MOVES } from '../../../src/data/enemies/enemy-moves.js';
import { ENEMY_SPRITES } from '../../../src/data/enemies/enemy-sprites.js';
import { KRUT_MOVES } from '../../../src/data/enemies/moves/krut-moves.js';
import { WALL_BOSSES } from '../../../src/data/enemies/types/wall-bosses.js';
import { moveLength } from '../../../src/data/moves/define-move.js';
import { RAIN } from '../../../src/sim/hazards/krut-rain.js';
import { readPngAlpha } from '../../support/png-alpha.js';

const HALF_A_SECOND = 30;
const LOOT_TIME = 600;

// a move and those it goes on into
function chainFrom(id) {
  const chain = [];
  for (let next = id; next && !chain.includes(next); next = ENEMY_MOVES[next].then) {
    chain.push(next);
  }

  return chain;
}

const kitStarts = [
  KRUT_KIT.greeting,
  ...KRUT_KIT.close.moves,
  ...KRUT_KIT.skills.map(({ move }) => move),
  ...Object.values(KRUT_KIT.phaseTwo.swaps),
  KRUT_KIT.ultimate.move,
  WALL_BOSSES.krut.kneels,
];

describe('the moves of Krut', () => {
  it('are all reached from his kit, each going on into one that exists', () => {
    expect(new Set(kitStarts.flatMap(chainFrom))).toEqual(new Set(Object.keys(KRUT_MOVES)));
  });

  it('play frames their strips have, the last one before the move is over', () => {
    const { strips } = ENEMY_SPRITES.krut;
    for (const [id, move] of Object.entries(KRUT_MOVES)) {
      if (move.flaps) {
        continue;
      }

      const steps = move.frameOrder ?? move.frameAt.map((_, frame) => frame);
      expect(steps, id).toHaveLength(move.frameAt.length);
      expect(Math.max(...steps), id).toBeLessThan(strips[move.strip].frames);
      expect(move.frameAt[0], id).toBe(0);
      expect(move.frameAt.at(-1), id).toBeLessThan(moveLength(move));
    }
  });

  it('fly every leg inside the move, one after another', () => {
    for (const [id, move] of Object.entries(KRUT_MOVES)) {
      let from = 0;
      for (const leg of move.legs ?? []) {
        expect(leg.from, id).toBeGreaterThanOrEqual(from);
        expect(leg.until, id).toBeGreaterThan(leg.from);
        from = leg.until;
      }

      expect(from, id).toBeLessThanOrEqual(moveLength(move));
    }
  });

  it('show each blow half a second before it can land', () => {
    const { krutBuffet, krutSwoop, krutFeathers, krutStoop, krutRear, krutInStorm } = KRUT_MOVES;
    expect(krutBuffet.startup).toBeGreaterThanOrEqual(HALF_A_SECOND);
    expect(krutSwoop.startup - krutSwoop.pass.shadowAt).toBeGreaterThanOrEqual(HALF_A_SECOND);
    expect(krutSwoop.pass.ticks).toBe(krutSwoop.active);
    expect(krutFeathers.feathersAt).toBeGreaterThanOrEqual(HALF_A_SECOND);
    expect(krutStoop.stoop.still).toBeGreaterThanOrEqual(HALF_A_SECOND);
    expect(krutRear.gale.warn).toBeGreaterThanOrEqual(HALF_A_SECOND);
    expect(krutInStorm.startup - krutInStorm.eyes.at).toBeGreaterThanOrEqual(HALF_A_SECOND);
    expect(RAIN.warn).toBeGreaterThanOrEqual(HALF_A_SECOND);
  });

  it('leave him out of reach for a few seconds at the most', () => {
    for (const start of kitStarts) {
      const hidden = chainFrom(start).reduce((sum, id) => {
        const [from, until] = KRUT_MOVES[id].asStone ?? [0, 0];

        return sum + until - from;
      }, 0);
      expect(hidden, start).toBeLessThan(LOOT_TIME / 1.8);
    }
  });
});

describe('Krut himself', () => {
  it('is as tough as the last roads’ bosses, and is only ever calmed', () => {
    const { krut } = WALL_BOSSES;
    expect(krut.hp).toBe(355);
    expect(krut.yields.banner).toBe('Krut is calm');
    expect(ENEMY_SPRITES.krut.density).toBe(krut.scale);
  });

  it('is struck on his head, trunk and legs, as wide as they are drawn, and not on his wings', () => {
    const { frameWidth, frameHeight, feetX, feetY, density, strips } = ENEMY_SPRITES.krut;
    const sheet = readPngAlpha(
      new URL('../../../assets/sprites/enemies/krut.png', import.meta.url),
    );
    const [behind, top, width] = WALL_BOSSES.krut.hurtShape;
    const unit = 2 * density;
    // standing with his wings folded (perch), the middle of each side of the box is on his body
    const painted = (ahead, up) =>
      sheet.alpha(
        Math.round(feetX + ahead * unit),
        Math.round(strips.perch.row * frameHeight + feetY - up * unit),
      ) > 0;

    expect(frameWidth).toBeGreaterThan(width * unit * 4);
    expect([painted(2 - behind, 30), painted(width - behind - 2, 30), painted(0, top - 8)]).toEqual(
      [true, true, true],
    );
  });
});
