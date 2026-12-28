import { describe, expect, it } from 'vitest';
import { ENEMY_SPRITES } from '../../../../src/data/enemies/enemy-sprites.js';
import { LEAVING, WAKING, YIELDING } from '../../../../src/data/wall-soldiers.js';
import { isPartOfWall, ownFrame } from '../../../../src/sim/wall/stone-frames.js';

const SPRITE = ENEMY_SPRITES.stonespear;
const lengthOf = (parts) => parts.reduce((sum, [, ticks]) => sum + ticks, 0);

function framesOf(field, parts) {
  return Array.from({ length: lengthOf(parts) }, (_, i) =>
    ownFrame({ [field]: { parts, time: i + 1 }, def: { goesHome: true } }, SPRITE),
  );
}

describe('the frames of the way out of the wall', () => {
  it('are all on the sheet and go from half out to on his feet', () => {
    const shown = framesOf('inStone', WAKING).filter(Boolean);

    expect(shown.every(([strip, frame]) => frame < SPRITE.strips[strip].frames)).toBe(true);
    expect([...new Set(shown.map(([, frame]) => frame))]).toEqual([0, 1, 2, 3, 4, 5]);
  });

  it("are the wall's own to draw until he steps", () => {
    const at = (time) => isPartOfWall({ inStone: { parts: WAKING, time } });

    expect(at(1)).toBe(true);
    expect(at(lengthOf(WAKING.slice(0, 4)))).toBe(true);
    expect(at(lengthOf(WAKING.slice(0, 4)) + 1)).toBe(false);
  });
});

describe('the frames of the way home', () => {
  it('are all on the sheet, and kneel before the light takes him', () => {
    for (const parts of [YIELDING, LEAVING]) {
      for (const shown of framesOf('goingHome', parts).filter(Boolean)) {
        expect(shown[1]).toBeLessThan(SPRITE.strips[shown[0]].frames);
      }
    }

    const strips = framesOf('goingHome', YIELDING)
      .filter(Boolean)
      .map(([strip]) => strip);
    expect([...new Set(strips)]).toEqual(['hurt', 'kneel']);
  });
});

describe('a shield up against a blow', () => {
  const soldier = (blockFlash) => ({ def: { goesHome: true, shieldRest: 130 }, blockFlash });

  it('shows for as long as the blow is turned', () => {
    expect(ownFrame(soldier(10), SPRITE)).toEqual(['block', 1]);
    expect(ownFrame(soldier(2), SPRITE)).toEqual(['block', 0]);
    expect(ownFrame(soldier(0), SPRITE)).toBeNull();
  });

  it('is nothing to one without the strip', () => {
    expect(ownFrame(soldier(10), ENEMY_SPRITES.stonedrum)).toBeNull();
  });
});
