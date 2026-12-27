import { expect, it } from 'vitest';
import { BREAKABLE_KINDS } from '../../../src/data/lake-hazards.js';
import { LAKE_PROP_SETS } from '../../../src/data/lake-prop-sets.js';
import { LAKE_SPRITES } from '../../../src/data/lake-sprites.js';
import { MISSIONS } from '../../../src/data/missions/index.js';

it('every breakable on a road is in that road’s own sheet, whole and broken', () => {
  for (const { name, lakeProps = 'lake', breakables } of MISSIONS) {
    const { frames } = LAKE_SPRITES[LAKE_PROP_SETS[lakeProps].breakables];

    for (const { kind } of breakables) {
      expect(BREAKABLE_KINDS[kind].frame + 1, `${name}: ${kind}`).toBeLessThan(frames);
    }
  }
});
