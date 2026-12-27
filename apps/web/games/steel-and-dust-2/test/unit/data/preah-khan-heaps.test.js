import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { BREAKABLE_KINDS } from '../../../src/data/lake-hazards.js';
import { LAKE_PROP_SETS } from '../../../src/data/lake-prop-sets.js';
import { LAKE_SPRITES } from '../../../src/data/lake-sprites.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { waterAt } from '../../../src/data/missions/moats.js';
import { floorBelow } from '../../../src/sim/stage/terrain.js';
import { readPngAlpha } from '../../support/png-alpha.js';

const { breakables, crates, terrain, lakeProps } = MISSIONS.find(
  ({ theme }) => theme === 'preahKhan',
);
const { wholes, crate, breakables: sheetName } = LAKE_PROP_SETS[lakeProps];
const { file, frameWidth, frameHeight, anchorX } = LAKE_SPRITES[sheetName];
const ASSETS = join(import.meta.dirname, '../../../assets');
const sheet = readPngAlpha(join(ASSETS, 'sprites/lake', file));
const stone = readPngAlpha(join(ASSETS, 'backdrops/preah-khan/moat/stump-painted-0.png'));
// a painted pixel or two over an edge is a lip, not a thing in the air
const LIP = 3;

function framesOf(thing, place) {
  const looks = thing.look ? [thing.look] : wholes[thing.kind];
  const [whole, broken = BREAKABLE_KINDS[thing.kind].frame + 1] = [
    looks[place % looks.length],
  ].flat();

  return { whole, broken };
}

const isPainted = (column) =>
  Array.from({ length: frameHeight }, (_, y) => sheet.alpha(column, y)).some(Boolean);

function reachOf(frame) {
  const columns = Array.from({ length: frameWidth }, (_, x) => x).filter((x) =>
    isPainted(frame * frameWidth + x),
  );

  return [columns[0] - anchorX + LIP, columns.at(-1) - anchorX - LIP];
}

// a ledge that ends in a drop: ground that rises there is a wall, which hides nothing and lets nothing fall
const hangs = ({ x, y }, frame) =>
  reachOf(frame).some((side) => floorBelow(terrain, x + side, y - 2) > y + 1);

describe('what breaks on the ledges of the road to Preah Khan', () => {
  // the raft carries its own
  const ashore = breakables
    .map((thing, place) => ({ thing, ...framesOf(thing, place) }))
    .filter(({ thing }) => !thing.aboard);
  const standing = ashore.filter(({ thing }) => !waterAt(terrain, thing.x));
  const onStones = ashore.filter(({ thing }) => waterAt(terrain, thing.x));

  it.each(['whole', 'broken'])('stands on its ledge with all of it, %s', (state) => {
    const inTheAir = standing.filter((one) => hangs(one.thing, one[state]));

    expect(inTheAir.map(({ thing }) => `${thing.kind} at ${thing.x}`)).toEqual([]);
  });

  it('leaves its foot on a stone in the water, where nothing wider would lie', () => {
    const SLAB = 6;
    const slab = Array.from({ length: stone.width }, (_, x) => x).filter((x) =>
      stone.alpha(x, SLAB),
    );

    expect(onStones.map(({ thing }) => thing.kind)).toEqual(['jar']);
    for (const { broken } of onStones) {
      expect(reachOf(broken).every((side) => Math.abs(side) + LIP <= slab.length / 2)).toBe(true);
    }
  });

  it.each(crate)('holds a crate of food whole, in frame %s of it', (frame) => {
    expect(crates.filter((one) => hangs(one, frame)).map(({ x }) => x)).toEqual([]);
  });
});
