import { describe, expect, it } from 'vitest';
import { LAKE_COLORS } from '../../../../src/art/lake-colors.js';
import { BOAT_DECK_Y, BOAT_KINDS, LAKE } from '../../../../src/data/boats.js';
import { LAKE_SPRITES } from '../../../../src/data/lake-sprites.js';
import { createPainter } from '../../../../src/render/painter.js';
import { drawFerryRipples, drawFerryRope } from '../../../../src/render/scene/ferry-rope.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const LANDINGS = [
  { kind: 'pdStageNear', x: 100, y: BOAT_DECK_Y },
  { kind: 'pdStageFar', x: 700, y: BOAT_DECK_Y },
];
const STRANDS = ['rope', 'ropeLight', 'ropeWet', 'ropeWetLight'].map((name) => LAKE_COLORS[name]);
const ferryAt = (x) => ({ kind: 'pdFerry', x, y: BOAT_DECK_Y, width: 112, mooring: 588 });

function rowsOf(boats, { cameraX = 0, landings = LANDINGS, tick = 0 } = {}) {
  const { context, log } = createRecordingContext(null);
  drawFerryRope(createPainter(context), { boats, landings, cameraX, tick });

  let color = null;
  const rows = {};
  for (const call of log) {
    if (call.startsWith('fillStyle=')) {
      color = call.slice('fillStyle='.length);
    } else if (call.startsWith('fillRect(') && STRANDS.includes(color)) {
      const [x, y, , height] = call.slice('fillRect('.length, -1).split(',').map(Number);
      rows[x] = y + height - 1;
    }
  }

  return rows;
}

const wheelOf = (sprite, thing, { left, top }) => [
  thing.x - left + sprite.ropeAt[0],
  thing.y - top + sprite.ropeAt[1],
];

describe("the ferry's rope", () => {
  const boat = ferryAt(300);
  const { deckLeft, topY } = BOAT_KINDS.pdFerry;
  const [wheelX, wheelY] = wheelOf(BOAT_KINDS.pdFerry, boat, { left: deckLeft, top: topY });

  it('runs from the near post to the wheel on the boat, with no column left out near the landing', () => {
    const { pdStageNear: near } = LAKE_SPRITES;
    const moored = rowsOf([ferryAt(140)]);
    const [from] = wheelOf(near, LANDINGS[0], { left: near.anchorX, top: near.anchorY });
    const wheel = 140 - deckLeft + BOAT_KINDS.pdFerry.ropeAt[0];
    const between = Object.keys(moored).filter((x) => x >= from && x <= wheel);

    expect(between).toHaveLength(wheel - from + 1);
    expect(moored[wheel]).toBe(wheelY);
  });

  it('falls off the wheel on both sides in one sagging curve, never level and never cornered', () => {
    const seen = rowsOf([boat], { cameraX: 160 });
    for (const side of [-1, 1]) {
      const falls = Array.from({ length: 90 }, (_, i) => seen[wheelX + side * (i + 1)]).filter(
        Boolean,
      );
      const steps = falls.slice(12).map((row, i) => row - falls[i]);

      expect(falls.length).toBeGreaterThan(70);
      expect(Math.min(...steps)).toBeGreaterThan(0);
      expect(steps[0]).toBeGreaterThan(steps[steps.length - 1]);
      expect(Math.max(...steps.slice(1).map((step, i) => Math.abs(step - steps[i])))).toBeLessThan(
        3,
      );
    }
  });

  it('goes under the water, and is seen no deeper than its line', () => {
    const rows = rowsOf([boat]);

    expect(Math.max(...Object.values(rows))).toBe(LAKE.level);
    expect(Object.keys(rows).length).toBeLessThan(384 - 60);
  });

  it('ripples the water on each side of the boat where it goes in, and nowhere while it hangs clear', () => {
    const ripplesOf = (landings, x) => {
      const { context, log } = createRecordingContext(null);
      drawFerryRipples(createPainter(context), {
        boats: [ferryAt(x)],
        landings,
        cameraX: 160,
        tick: 0,
      });

      return log
        .filter((call) => call.startsWith('fillRect('))
        .map((call) => Number(call.slice('fillRect('.length).split(',')[0]));
    };
    const spots = ripplesOf(LANDINGS, 300);

    expect(Math.min(...spots)).toBeLessThan(wheelX - 80);
    expect(Math.max(...spots)).toBeGreaterThan(wheelX + 80);
    expect(ripplesOf([{ ...LANDINGS[0], x: 260 }], 300)).toEqual([]);
  });

  it('follows the boat over', () => {
    expect(rowsOf([ferryAt(400)], { cameraX: 200 })[wheelX + 100]).toBe(wheelY);
  });

  it('is not there without a boat hauled on a rope, or where no landing holds one', () => {
    expect(rowsOf([{ ...boat, kind: 'ferry' }])).toEqual({});
    expect(rowsOf([boat], { landings: [] })).toEqual({});
    expect(rowsOf(undefined)).toEqual({});
  });
});
