import { describe, expect, it } from 'vitest';
import { groundData } from '../../../../dev/scan/src/data/ground-data.js';
import { walkData } from '../../../../dev/scan/src/data/walk-data.js';
import { VIEW_HEIGHT } from '../../../../src/config.js';
import { MISSIONS } from '../../../../src/data/missions/index.js';

const THEMES = ['phnomDa', 'preahKhan', 'banteayChhmar'];
const missionOf = (name) => MISSIONS.find(({ theme }) => theme === name);

const walkOf = (mission) => walkData(mission, { ...mission.terrain, platforms: [] });

// a line has ground under it where a block's top is at its height; a block begins at the top of the
// screen, also where the wall goes on over it
const isCarried = (blocks, [x, y]) =>
  blocks.some(
    (block) => x >= block.x && x < block.x + block.width && Math.abs(block.y - Math.max(0, y)) <= 1,
  );

// a pier or a deck is a picture over open water: the hero walks on it with no stone under him
const isDeck = ({ zones }, [x, y]) =>
  zones.some(({ tiles }) =>
    tiles.hollows.some(({ from, to, bottom }) => x >= from && x < to && bottom <= y),
  );

describe.each(THEMES)('the data of a scan of %s', (theme) => {
  const mission = missionOf(theme);
  const blocks = groundData(mission);

  it('has solid blocks of whole pixels on the screen, each with its stone', () => {
    expect(blocks.length).toBeGreaterThan(20);
    for (const { x, y, width, height, material } of blocks) {
      expect([x, y, width, height].every(Number.isInteger)).toBe(true);
      expect(width).toBeGreaterThan(0);
      expect(y + height).toBeLessThanOrEqual(VIEW_HEIGHT);
      expect(material).toBeTruthy();
    }
  });

  it('has the line the hero walks on along the tops of those blocks, but for its decks', () => {
    const lines = walkOf(mission);
    const starts = lines.map(([first]) => first).filter((point) => !isDeck(mission, point));

    expect(lines.length).toBeGreaterThan(0);
    expect(starts.filter((point) => !isCarried(blocks, point))).toEqual([]);
  });
});
