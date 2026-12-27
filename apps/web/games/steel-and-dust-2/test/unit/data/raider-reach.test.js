import { describe, expect, it } from 'vitest';
import { RENDER_SCALE } from '../../../src/config.js';
import { LYING_REACH } from '../../../src/data/enemies/raider-reach.js';
import { ENEMY_TYPES } from '../../../src/data/enemies/enemy-types.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { missionEnemyKinds } from '../../../src/data/missions/mission-enemies.js';
import { readSheet } from '../../support/sheet-cells.js';

const ROAD = MISSIONS.findIndex((mission) => mission.bodyOverhang !== undefined);
const RAIDERS = [...missionEnemyKinds(ROAD)]
  .map((kind) => ENEMY_TYPES[kind])
  .filter(({ boss }) => !boss)
  .map(({ sprite }) => sprite);

// how far the last frame of a strip is drawn behind the feet's spot and before it, in world px
function drawnReach(sheet, strip) {
  const { sprite, image, cellOf } = readSheet(sheet);
  const cell = cellOf(strip, sprite.strips[strip].frames - 1);
  const drawn = Array.from({ length: cell.width }, (_, x) => x).filter((x) =>
    Array.from({ length: cell.height }, (_, y) => y).some(
      (y) => image.alpha(cell.left + x, cell.top + y) > 0,
    ),
  );

  return [
    Math.ceil((sprite.feetX - drawn[0]) / RENDER_SCALE),
    Math.ceil((drawn.at(-1) + 1 - sprite.feetX) / RENDER_SCALE),
  ];
}

describe('how far a raider lies from his feet', () => {
  it('is known for every raider of a road that keeps its bodies on the floor', () => {
    expect(Object.keys(LYING_REACH)).toEqual(expect.arrayContaining(RAIDERS));
  });

  it.each(Object.keys(LYING_REACH))('is as his sheet draws him: %s', (sheet) => {
    const drawn = drawnReach(sheet, 'ko');

    LYING_REACH[sheet].forEach((reach, end) => {
      expect(Math.abs(reach - drawn[end])).toBeLessThanOrEqual(1);
    });
  });
});
