import { describe, expect, it } from 'vitest';
import { ENEMY_TYPES } from '../../../../src/data/enemies/enemy-types.js';
import { AP_COLORS } from '../../../../src/art/ap-colors.js';
import {
  drawHairOnFloor,
  drawLockEdges,
  locksAt,
} from '../../../../src/render/fighters/hair-on-floor.js';
import { createPainter } from '../../../../src/render/painter.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const GROUND = 184;
const apAt = (y, own = {}) => ({
  ...{ def: ENEMY_TYPES.ap, x: 200, y, scale: 1.5, animTime: 0, facing: 1 },
  ...{ state: 'idle', move: null, moveTime: 0, ai: { greeted: true } },
  ...own,
});

function record(draw, fighter) {
  const { context, log } = createRecordingContext(null);
  draw(createPainter(context), { fighter, ground: GROUND }, () => log.push('drawn'));

  return log;
}

const rightOf = ({ left, width }) => left + width;

describe('the hair of one who floats low', () => {
  it('hangs free while its point is over the floor', () => {
    expect(record(drawHairOnFloor, apAt(GROUND - 80))).toEqual(['drawn']);
    expect(record(drawLockEdges, apAt(GROUND - 80))).toEqual([]);
  });

  it('ends on the floor: nothing of her is drawn under the row it lies on', () => {
    const log = record(drawHairOnFloor, apAt(GROUND - 30));
    const ends = log
      .filter((line) => line.startsWith('rect('))
      .map((line) => line.match(/-?[\d.]+/g).map(Number))
      .map(([, top, , height]) => top + height);

    expect(ends.length).toBeGreaterThan(0);
    expect(Math.max(...ends)).toBe(GROUND + 1);
  });

  // carried over the raised side of the court she lost her face, and only the crown of her hair was left
  it('never takes away anything of her above her chin, however low she is', () => {
    for (let over = -20; over <= 60; over += 4) {
      const y = GROUND - over;
      const { context, log } = createRecordingContext(null);
      const at = { fighter: apAt(y), ground: GROUND };
      drawHairOnFloor(createPainter(context), at, () => log.push('drawn'));
      const whole = log
        .filter((line) => line.startsWith('rect('))
        .map((line) => line.match(/-?[\d.]+/g).map(Number))
        .filter(([, , , height]) => height > 100);

      for (const [, top, , height] of whole) {
        expect(top + height, `${over} over the floor`).toBeGreaterThanOrEqual(y + 14);
      }
    }
  });

  // cut into a row of teeth at one height it looked sawn off
  it('ends in a few broad locks of many widths, each run out to a bent point', () => {
    const locks = locksAt(200, GROUND);
    const round = locks.filter(({ whole }) => whole.left > 168 && rightOf(whole) < 232);
    expect(round.length).toBeLessThan(8);
    expect(new Set(locks.map(({ whole }) => whole.width)).size).toBeGreaterThan(4);

    for (const { whole, rows } of locks) {
      const last = rows[rows.length - 1];
      const bend = last.left + last.width / 2 - (whole.left + whole.width / 2);
      expect(rows.length).toBeGreaterThanOrEqual(10);
      expect(rows.length).toBeLessThanOrEqual(14);
      expect(last.width).toBeLessThanOrEqual(3);
      expect(Math.abs(bend)).toBeGreaterThanOrEqual(3);
      expect(Math.abs(bend)).toBeLessThanOrEqual(8);
      expect(Math.sign(bend)).toBe(whole.left + whole.width / 2 < 200 ? -1 : 1);
    }
  });

  it('has its dark line closed round each point', () => {
    const rects = record(drawLockEdges, apAt(GROUND - 30)).filter((line) =>
      line.startsWith('rect('),
    );
    const rows = locksAt(200, GROUND + 1).flatMap((lock) => lock.rows);

    expect(rects).toHaveLength(rows.length * 2);
    expect(AP_COLORS.line).toBeTruthy();
  });

  it('leaves whoever stands on it as they are', () => {
    expect(record(drawHairOnFloor, { def: {}, x: 200, y: GROUND })).toEqual(['drawn']);
  });
});
