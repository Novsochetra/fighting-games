import { describe, expect, it } from 'vitest';
import { LAKE_COLORS, ROPE_INKS } from '../../../../src/art/lake-colors.js';
import { BOAT_DECK_Y, BOAT_KINDS, LAKE } from '../../../../src/data/boats.js';
import { LAKE_SPRITES } from '../../../../src/data/lake-sprites.js';
import { createPainter } from '../../../../src/render/painter.js';
import { drawFerryRipples, drawFerryRope } from '../../../../src/render/scene/ferry-rope.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const LANDINGS = [
  { kind: 'pdStageNear', x: 100, y: BOAT_DECK_Y },
  { kind: 'pdStageFar', x: 700, y: BOAT_DECK_Y },
];
const { rope, ropeLight, ropeWet, ropeWetLight } = LAKE_COLORS;
const TWISTED = ROPE_INKS.evening;
const STRANDS = [rope, ropeLight, ropeWet, ropeWetLight, TWISTED.light, TWISTED.body];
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
      const [x, y, width, height] = call.slice('fillRect('.length, -1).split(',').map(Number);
      for (let i = 0; i < width; i++) {
        rows[x + i] = y + height - 1;
      }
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

const POSTS = [
  { kind: 'pkFerryPostNear', x: 100, y: BOAT_DECK_Y },
  { kind: 'pkFerryPostFar', x: 700, y: BOAT_DECK_Y },
];
const RAFT = BOAT_KINDS.ropeRaft;
const raftAt = (x) => ({ kind: 'ropeRaft', x, y: BOAT_DECK_Y, width: 96, mooring: 604 });

describe('the light rope of a raft', () => {
  const boat = raftAt(300);
  const rows = rowsOf([boat], { landings: POSTS });
  const heads = RAFT.ropeAt.map((ropeAt) =>
    wheelOf({ ropeAt }, boat, { left: RAFT.deckLeft, top: RAFT.topY }),
  );

  it('runs from post to post over the heads of both on the raft, with no column left out', () => {
    const { pkFerryPostNear: near, pkFerryPostFar: far } = LAKE_SPRITES;
    const [from] = wheelOf(near, POSTS[0], { left: near.anchorX, top: near.anchorY });
    const [to] = wheelOf(far, POSTS[1], { left: far.anchorX, top: far.anchorY });
    const columns = Object.keys(rows).map(Number);

    expect(heads.slice(0, 1).map(([x]) => rows[x])).toEqual([heads[0][1]]);
    expect([Math.min(...columns), columns.length]).toEqual([from, Math.min(384, to) - from]);
  });

  // near its post it hangs steeper than a row a column, and lay there in crumbs
  it('holds together where it is steep', () => {
    const { context, log } = createRecordingContext(null);
    drawFerryRope(createPainter(context), {
      ...{ boats: [raftAt(118)], landings: POSTS, cameraX: 0, tick: 0 },
    });
    const taken = new Set();
    for (const call of log.filter((line) => line.startsWith('fillRect('))) {
      const [x, y, width, height] = call.slice('fillRect('.length, -1).split(',').map(Number);
      for (let i = 0; i < width * height; i++) {
        taken.add(`${x + (i % width)},${y + Math.floor(i / width)}`);
      }
    }

    const reached = new Set();
    const next = [[...taken][0]];
    while (next.length) {
      const cell = next.pop();
      if (taken.has(cell) && !reached.has(cell)) {
        reached.add(cell);
        const [x, y] = cell.split(',').map(Number);
        next.push(`${x - 1},${y}`, `${x + 1},${y}`, `${x},${y - 1}`, `${x},${y + 1}`);
      }
    }

    expect(reached.size).toBe(taken.size);
  });

  it('keeps its dark edge beside it where it is steep', () => {
    const { context, log } = createRecordingContext(null);
    drawFerryRope(createPainter(context), {
      ...{ boats: [raftAt(100)], landings: POSTS, cameraX: 0, tick: 0 },
    });
    const tall = log.findIndex((line) => /^fillRect\([^)]*,1,[2-9]\)$/.test(line));

    expect(tall).toBeGreaterThan(0);
    expect(log.slice(0, tall).findLast((line) => line.startsWith('fillStyle='))).toBe(
      `fillStyle=${TWISTED.edge}`,
    );
  });

  // drawn a column at a time, its seams showed while the picture shook, and it looked dotted
  it('is one piece as long as it lies on one row', () => {
    const { context, log } = createRecordingContext(null);
    drawFerryRope(createPainter(context), { boats: [boat], landings: POSTS, cameraX: 0, tick: 0 });
    const lengthsOf = (color) => {
      const from = log.map((line, i) => (line === `fillStyle=${color}` ? i + 1 : -1));

      return from.map((i) => /,(\d+),1\)$/.exec(log[i])).map((found) => Number(found?.[1] ?? 0));
    };

    expect(Math.max(...lengthsOf(TWISTED.body))).toBeGreaterThan(20);
    expect(Math.max(...lengthsOf(TWISTED.edge))).toBeGreaterThan(20);
  });

  it('hangs between them, clear of the water', () => {
    const [stern, bow] = heads;
    const middle = rows[Math.round((stern[0] + Math.min(bow[0], 383)) / 2)];

    expect(middle).toBeGreaterThan((stern[1] + bow[1]) / 2);
    expect(Math.max(...Object.values(rows))).toBeLessThan(BOAT_DECK_Y);
  });

  it('follows the raft over', () => {
    const [[x, y]] = heads;
    expect(rowsOf([raftAt(400)], { landings: POSTS, cameraX: 200 })[x + 100]).toBe(y);
  });
});
