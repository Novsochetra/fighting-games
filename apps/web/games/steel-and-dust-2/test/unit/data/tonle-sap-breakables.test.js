import { expect, it } from 'vitest';
import { breakableLook, ownSheet } from '../../../src/data/breakable-looks.js';
import { LAKE_SPRITES } from '../../../src/data/lake-sprites.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { TONLE_SAP_KINDS } from '../../../src/data/tonle-sap-breakables.js';
import { breakableBox, crateBox } from '../../../src/sim/combat/boxes.js';
import { readPngAlpha } from '../../support/png-alpha.js';

const mission = MISSIONS.find(({ theme }) => theme === 'tonleSap');
const [forest] = mission.zones.slice(-3);
const { tsBreakables: sheet } = LAKE_SPRITES;
const picture = readPngAlpha(
  new URL(`../../../assets/sprites/lake/${sheet.file}`, import.meta.url),
);

function paintedBox(frame) {
  const columns = Array.from({ length: sheet.frameWidth }, (_, x) => x);
  const rows = Array.from({ length: sheet.frameHeight }, (_, y) => y);
  const isPainted = (x, y) => picture.alpha(frame * sheet.frameWidth + x, y) > 0;
  const wide = columns.filter((x) => rows.some((y) => isPainted(x, y)));
  const tall = rows.filter((y) => columns.some((x) => isPainted(x, y)));

  return { width: wide.length, height: tall.length };
}

it.each(Object.entries(TONLE_SAP_KINDS))('%s is struck where it is painted', (kind, { frame }) => {
  const box = breakableBox({ x: 0, y: 0, kind });
  const painted = paintedBox(frame);

  expect(Math.abs(box.width - painted.width)).toBeLessThanOrEqual(3);
  expect(painted.height - box.height).toBeGreaterThanOrEqual(0);
  expect(painted.height - box.height).toBeLessThanOrEqual(4);
});

it('the forest and the ship have things of their own, and the road before them keeps the clay and the straw', () => {
  const isOwn = (thing) => ownSheet(thing) === 'tsBreakables';
  for (const thing of [...mission.breakables, ...mission.crates]) {
    expect(Boolean(thing.kind) && isOwn(thing), `${thing.kind} at ${thing.x}`).toBe(
      thing.x > forest.left - 192,
    );
  }
});

it('the food is always in the same two of them, and nothing else is', () => {
  const foodIn = new Set(mission.crates.map(({ kind }) => kind).filter(Boolean));
  expect([...foodIn]).toEqual(['forestChest', 'shipBox']);
  expect(mission.breakables.some(({ kind }) => foodIn.has(kind))).toBe(false);
});

it('a crate of a kind is as wide to strike as it is seen, and any other as it was', () => {
  const crate = { x: 100, y: 176 };
  expect(crateBox({ ...crate, kind: 'shipBox' })).toEqual(
    breakableBox({ ...crate, kind: 'shipBox' }),
  );
  expect(crateBox(crate)).toEqual({ x: 92, y: 161, width: 16, height: 15 });
  expect(breakableLook({ kind: 'shipBox' }, 0)).toEqual({ whole: 10, broken: 11 });
});
