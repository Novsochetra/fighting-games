import { expect, it } from 'vitest';
import { ownSheet } from '../../../src/data/breakable-looks.js';
import { BREAKABLE_KINDS } from '../../../src/data/lake-hazards.js';
import { LAKE_PROP_SETS } from '../../../src/data/lake-prop-sets.js';
import { LAKE_SPRITES } from '../../../src/data/lake-sprites.js';
import { MISSIONS } from '../../../src/data/missions/index.js';

it('every breakable on a road is in its own sheet or the road’s, whole and broken', () => {
  for (const { name, lakeProps = 'lake', breakables } of MISSIONS) {
    for (const { kind } of breakables) {
      const { frames } = LAKE_SPRITES[ownSheet({ kind }) ?? LAKE_PROP_SETS[lakeProps].breakables];
      expect(BREAKABLE_KINDS[kind].frame + 1, `${name}: ${kind}`).toBeLessThan(frames);
    }
  }
});
