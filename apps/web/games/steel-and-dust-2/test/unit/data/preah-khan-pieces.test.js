import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { PREAH_KHAN as BACKDROP } from '../../../src/data/backdrops/preah-khan.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import { pngSize } from '../../support/png-size.js';

const FOLDER = join(import.meta.dirname, '../../../assets/backdrops/preah-khan');
const sizeOf = (name) => pngSize(join(FOLDER, `${name}.png`));

const mission = MISSIONS.find((one) => one.theme === 'preahKhan');
const { terrain } = mission;

// the walk under a deck's middle: another deck there, or the ground
function floorUnder(deck) {
  const x = deck.x + deck.width / 2;
  const under = terrain.platforms
    .filter((other) => other.y > deck.y && x >= other.x && x < other.x + other.width)
    .map(({ y }) => y);

  return Math.min(...under, groundAt(terrain, x));
}

describe("Preah Khan's shared pieces", () => {
  it('paint every back wall that asks for a painting', () => {
    const asked = mission.zones.flatMap(({ tiles }) => tiles.backs.map(({ texture }) => texture));
    for (const name of asked.filter(Boolean)) {
      expect(BACKDROP.backTextures).toContain(name);
      expect(sizeOf(name).width, name).toBeGreaterThan(0);
    }
  });

  it('play frames of one size each', () => {
    for (const [name, { frames }] of Object.entries(BACKDROP.dress)) {
      const sizes = (frames ?? []).map((frame) => JSON.stringify(sizeOf(frame)));

      expect(new Set(sizes).size, name).toBeLessThanOrEqual(1);
    }
  });

  // the lookout stands on the scaffold's own floor, beside its deck and not on it
  it('stand their timber decks on the floor, a row or two in it at most', () => {
    const onLegs = new Set(['pkScaffold80', 'pkTrestle96', 'pkTrestle48']);
    for (const deck of terrain.platforms.filter(({ kind }) => onLegs.has(kind))) {
      const { file, walk } = BACKDROP.decks[deck.kind];
      const legs = sizeOf(file).height - walk;
      const drop = floorUnder(deck) - deck.y;

      expect(legs, deck.kind).toBeGreaterThanOrEqual(drop);
      expect(legs, deck.kind).toBeLessThanOrEqual(drop + 2);
    }

    const [lookout] = terrain.platforms.filter(({ kind }) => kind === 'pkLookout48');
    const { file, walk } = BACKDROP.decks.pkLookout48;

    expect(sizeOf(file).height - walk).toBe(groundAt(terrain, lookout.x) - lookout.y);
  });

  it('leave a fallen load as tall and as wide as the step it is', () => {
    const { width, height } = sizeOf(BACKDROP.dress[BACKDROP.fallingBlocks.block].file);
    const [load] = mission.fallingBlocks.filter(({ stays }) => stays);

    expect(load.size).toEqual([width, height]);
  });
});
