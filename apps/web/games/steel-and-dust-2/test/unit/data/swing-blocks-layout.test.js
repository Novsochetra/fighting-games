import { describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { groundAt } from '../../../src/data/missions/terrain.js';
import { SWING_BLOCK } from '../../../src/data/swing-blocks.js';

const { back, length, halfWidth } = SWING_BLOCK;
const REACH = Math.sin((back * Math.PI) / 180) * length + halfWidth;

const placed = MISSIONS.flatMap((mission) =>
  mission.swingBlocks.map((block) => ({ mission, block, label: `${mission.name} at ${block.x}` })),
);

describe('the slung stones on the roads', () => {
  it('hang from the gantry of the Numbering Yard', () => {
    expect(placed.map(({ mission }) => mission.theme)).toEqual(['banteayChhmar']);
  });

  it('each swing over level ground inside a fight, clear of crates, jars and decks', () => {
    for (const { mission, block, label } of placed) {
      const near = ({ x, width = 0 }) => x < block.x + REACH && x + width > block.x - REACH;
      const heights = new Set();
      for (let x = block.x - REACH; x <= block.x + REACH; x++) {
        heights.add(groundAt(mission.terrain, x));
      }

      expect(heights.size, label).toBe(1);
      expect(
        [...mission.crates, ...mission.breakables, ...mission.terrain.platforms].filter(near),
        label,
      ).toEqual([]);
      expect(mission.zones.some(({ left, right }) => block.x > left && block.x < right)).toBe(true);
    }
  });
});
