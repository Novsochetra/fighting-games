import { describe, expect, it } from 'vitest';
import { drawHair, drawWound, strandsUpTo } from '../../../../src/render/fighters/hair-at-stone.js';
import { createPainter } from '../../../../src/render/painter.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

// a pillar, taller than she hangs, and a step of the court
const PILLAR = { at: 246, top: 130, foot: 194 };
const STEP = { at: 246, top: 178, foot: 194 };

const lashing = (own) => ({
  def: { floats: true },
  ...{ x: 200, y: 150, move: { beats: 'lash' }, ai: { stone: PILLAR } },
  ...own,
});

function record(draw, fighter) {
  const { context, log } = createRecordingContext(null);
  draw(createPainter(context), fighter, log);

  return log;
}

const hair = (fighter) =>
  record(
    (painter, boss, log) => drawHair(painter, { fighter: boss }, () => log.push('drawn')),
    fighter,
  );

function woundOf(fighter, frame) {
  const seen = [];
  record((painter, boss) => {
    const options = { fighter: boss, at: { frame, x: boss.x, facing: 1 } };
    drawWound(painter, options, (at) => seen.push(at));
  }, fighter);

  return seen;
}

describe('her hair against a stone', () => {
  it('ends a few pixels past its edge, no two strands side by side alike', () => {
    for (const [at, side] of [
      [246, 1],
      [154, -1],
    ]) {
      const ends = strandsUpTo({ at, side, top: 90 }, { x: 200, y: 150 }).map(({ left, width }) =>
        side > 0 ? left + width : left,
      );
      const past = ends.map((end) => (end - at) * side);
      expect(Math.min(...past)).toBeGreaterThan(0);
      expect(Math.max(...past)).toBeLessThan(6);
      expect(new Set(past).size).toBeGreaterThan(2);
    }
  });

  // the upper half of it ended in open air over a low stone, as if against glass
  it('goes on over a stone lower than itself', () => {
    const strips = strandsUpTo({ ...STEP, side: 1 }, { x: 200, y: 150 });
    const over = strips.filter(({ top, height }) => top + height <= STEP.top);
    const met = strips.filter(({ top, height }) => top + height > STEP.top);
    expect(over.length).toBeGreaterThan(10);
    expect(met.length).toBeGreaterThan(4);
    for (const { left, width } of over) {
      expect(left + width).toBeGreaterThan(STEP.at + 100);
    }

    for (const { left, width } of met) {
      expect(left + width).toBeLessThan(STEP.at + 6);
    }
  });

  it('never cuts into her face, however near the stone is', () => {
    const ends = strandsUpTo({ at: 203, side: 1, top: 90 }, { x: 200, y: 150 }).map(
      ({ left, width }) => left + width,
    );
    expect(Math.min(...ends)).toBeGreaterThan(212);
  });

  it('is cut only while she lashes at one', () => {
    expect(hair(lashing())).toContain('clip()');
    for (const own of [{ ai: { stone: null } }, { ai: {} }, { move: { beats: 'swoop' } }]) {
      expect(hair(lashing(own))).toEqual(['drawn']);
    }
  });

  it('winds its ends round the edge from the tick it strikes, once it has come so far', () => {
    expect(woundOf(lashing(), ['hairLash', 7])[0].frame).toEqual(['wound', 0]);
    const far = lashing({ ai: { stone: { ...PILLAR, at: 270 } } });
    expect(woundOf(far, ['hairLash', 7])).toEqual([]);
    expect(woundOf(far, ['hairLash', 8])[0].frame).toEqual(['wound', 0]);
  });

  it('winds them where there is a stone, never in the air over it', () => {
    const log = record(
      (painter, boss, seen) => {
        drawWound(
          painter,
          { fighter: boss, at: { frame: ['hairLash', 8], x: 200, facing: 1 } },
          () => seen.push('drawn'),
        );
      },
      lashing({ ai: { stone: STEP } }),
    );
    expect(log).toContain(`rect(213,${STEP.top},400,400)`);
  });

  it('winds its ends round the edge as it strikes, and lets go', () => {
    expect(woundOf(lashing(), ['hairLash', 8])).toEqual([
      { frame: ['wound', 0], x: 246, facing: 1 },
    ]);
    expect(woundOf(lashing(), ['hairLash', 9])[0].frame).toEqual(['wound', 1]);
    expect(woundOf(lashing(), ['hairLash', 11])).toEqual([]);
    expect(woundOf(lashing({ ai: { stone: null } }), ['hairLash', 8])).toEqual([]);
  });
});
