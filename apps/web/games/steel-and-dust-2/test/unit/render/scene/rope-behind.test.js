import { describe, expect, it } from 'vitest';
import { LAKE_COLORS, ROPE_INKS } from '../../../../src/art/lake-colors.js';
import { BOAT_DECK_Y, LAKE } from '../../../../src/data/boats.js';
import { createPainter } from '../../../../src/render/painter.js';
import { hangOf, hangingRow } from '../../../../src/render/scene/ferry-rope-hang.js';
import { drawFerryRope } from '../../../../src/render/scene/ferry-rope.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const LANDINGS = [
  { kind: 'bmStageNear', x: 100, y: BOAT_DECK_Y },
  { kind: 'bmStageFar', x: 700, y: BOAT_DECK_Y },
];
const ferry = { kind: 'bmRaft', x: 300, y: BOAT_DECK_Y, width: 144, mooring: 556 };

function logOf(look) {
  const { context, log } = createRecordingContext(null);
  drawFerryRope(createPainter(context), {
    boats: [ferry],
    landings: LANDINGS,
    cameraX: 0,
    tick: 0,
    ...look,
  });

  return log;
}

const rowsOf = (log) =>
  log.flatMap((call) => {
    const [, x, y] = call.match(/^fillRect\((-?\d+),(-?\d+)/) ?? [];

    return x === undefined ? [] : [Number(y)];
  });

describe('a slack rope that runs behind all that stands on the water', () => {
  it('is drawn once, with the water, and not again over the decks', () => {
    expect(logOf({ behind: true }).length).toBeGreaterThan(20);
    expect(logOf({})).toEqual([]);
  });

  it('keeps to its own inks, a red scrap of cloth on it', () => {
    const log = logOf({ behind: true });

    expect(log).toContain(`fillStyle=${ROPE_INKS.moat.edge}`);
    expect(log).toContain(`fillStyle=${ROPE_INKS.moat.rag[0]}`);
    expect(log).not.toContain(`fillStyle=${LAKE_COLORS.ropeEdge}`);
  });

  it('hangs over its middle the lower the more slack it has', () => {
    const [from, to] = [
      { x: 100, y: 130 },
      { x: 500, y: 137 },
    ];
    const middle = (slack) => hangingRow(hangOf({ from, to, rope: { slack }, sway: 0 }), 300);

    expect([middle(0.5), middle(1.5)]).toEqual([144, 164]);
  });

  it('lets a drop off it fall no lower than the water', () => {
    const rows = Array.from({ length: 100 }, (_, tick) => rowsOf(logOf({ behind: true, tick })));

    expect(Math.max(...rowsOf(logOf({ behind: true })))).toBeGreaterThan(BOAT_DECK_Y - 40);
    expect(Math.max(...rows.flat())).toBe(LAKE.surface);
  });
});
