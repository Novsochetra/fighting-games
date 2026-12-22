import { describe, expect, it } from 'vitest';
import { TITLE_SCENE_COLORS } from '../../../../src/art/title-scene.js';
import { drawLamps, flameOffset, lampFlicker } from '../../../../src/render/title/lamps.js';
import { PAINTING, drawnRects, drawnRows, record, ticksUpTo } from './title-recorder.js';

const LAMP = { x: 60, y: 100 };
const LAMPS = { kind: 'lamps', lamps: [LAMP] };
const TICKS = ticksUpTo(900, 1);
const colors = TITLE_SCENE_COLORS;
const lampsAt = (tick) =>
  record((painter) => drawLamps(painter, { effect: LAMPS, tick, colors, painting: PAINTING }));

describe('the oil lamps', () => {
  it('flicker between dim and bright, never two on one beat', () => {
    const burns = TICKS.map((tick) => lampFlicker(0, tick));
    expect(Math.min(...burns)).toBeGreaterThanOrEqual(0);
    expect(Math.max(...burns)).toBeLessThanOrEqual(1);
    expect(new Set(burns).size).toBeGreaterThan(3);
    expect(TICKS.some((tick) => lampFlicker(0, tick) !== lampFlicker(1, tick))).toBe(true);
  });

  it('hold the flame on its wick while its tip licks to and fro', () => {
    const tip = TICKS.map((tick) => flameOffset(LAMP, 0, { y: LAMP.y - 9, tick }));
    expect(Math.max(...tip)).toBeGreaterThan(0);
    expect(Math.min(...tip)).toBeLessThan(0);
    expect(tip.every((offset) => Math.abs(offset) <= 2)).toBe(true);
    expect(TICKS.every((tick) => flameOffset(LAMP, 0, { y: LAMP.y, tick }) === 0)).toBe(true);
  });

  it('move only the rows of the flame itself', () => {
    const rows = TICKS.flatMap((tick) => drawnRows(lampsAt(tick).log));
    expect(rows.length).toBeGreaterThan(0);
    for (const row of rows) {
      expect(row).toMatchObject({ x: LAMP.x - 3, width: 7 });
      expect(row.y).toBeLessThan(LAMP.y);
      expect(row.y).toBeGreaterThanOrEqual(LAMP.y - 9);
    }
  });

  it('light what is round them and leave the canvas as they found it', () => {
    const { log, context } = lampsAt(40);
    const halos = drawnRects(log);
    expect(halos.length).toBeGreaterThan(20);
    expect(halos.every(({ color }) => colors.lamp.includes(color))).toBe(true);
    expect(context.globalCompositeOperation).toBe('source-over');
    expect(context.globalAlpha).toBe(1);
  });
});
