import { describe, expect, it } from 'vitest';
import { createPainter } from '../../../../../src/render/painter.js';
import { drawHullLaps, lapAt } from '../../../../../src/render/scene/gallop/hull-laps.js';
import { createRecordingContext } from '../../../../support/recording-canvas.js';

const LAP = { long: 20, ticks: 100, slips: 12, along: [0.5, 0.2] };
const at = (tick) => lapAt(LAP, { tick, i: 0, width: 190 });

describe('the ripples along a hull seen under clear water', () => {
  it('each comes up out of nothing, slips astern and is gone, and comes up elsewhere', () => {
    expect(at(0).half).toBe(0);
    expect(at(50).half).toBe(10);
    expect(at(98).strength).toBeLessThan(0.1);
    expect(at(80).x).toBeLessThan(at(20).x);
    expect(at(150).x).toBeLessThan(at(50).x - 40);
  });

  it('are never a dashed line: three at the most, on more than one row', () => {
    const { context, log } = createRecordingContext(null);
    drawHullLaps(createPainter(context), { place: { x: 0 }, width: 190, tick: 60, waterline: 196 });
    const rows = new Set(
      log.filter((call) => call.startsWith('fillRect')).map((call) => call.split(',')[1].trim()),
    );

    expect(rows.size).toBeGreaterThan(1);
    expect(rows.size).toBeLessThan(4);
  });
});
