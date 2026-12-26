import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { NEAK_PEAN as ART } from '../../../src/data/backdrops/neak-pean.js';
import { CAUSEWAY_SCENE } from '../../../src/data/backdrops/neak-pean-scene-causeway.js';
import { GATE_TREE } from '../../../src/data/gallop-scenery.js';
import { CAUSEWAY_DRESS } from '../../../src/data/missions/specs/25-neak-pean-causeway-dress.js';
import { GALLOP_DRESS } from '../../../src/data/missions/specs/25-neak-pean-gallop-dress.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { readPngAlpha } from '../../support/png-alpha.js';

const FOLDER = join(import.meta.dirname, '../../../assets/backdrops/neak-pean/dress');
const mission = MISSIONS.find(({ theme }) => theme === 'neakPean');
const [, gallop, causeway] = mission.zones;

const tree = readPngAlpha(join(FOLDER, 'gl-gate-tree.png'));
const { sink } = ART.dress['gl-gate-tree'];
const walked = tree.height - sink;
const drawn = (x, y) => tree.alpha(x, y) > 0;

const placeOf = (dress, name) => dress.find(([, piece]) => piece === name)[0];
const inTree = (offset) => offset - GATE_TREE + tree.width / 2;

describe('the old fig where the raft lands', () => {
  it('is one tree, laid by both zones on the same spot of the road', () => {
    const byGallop = gallop.left + placeOf(GALLOP_DRESS, 'gl-gate-tree');
    const byCauseway = causeway.left + placeOf(CAUSEWAY_DRESS, 'gl-gate-tree');

    expect(byCauseway).toBe(byGallop);
  });

  it('has sky over its whole crown, on the screen', () => {
    const top = 184 - walked;
    const columns = Array.from({ length: tree.width }, (_, x) => x);

    expect(top).toBeGreaterThan(0);
    expect(columns.filter((x) => drawn(x, 0)).length).toBeLessThan(tree.width / 10);
  });

  it('hides with its trunk where the two scenes meet', () => {
    const rows = Array.from({ length: walked }, (_, y) => y);

    expect(rows.filter((y) => !drawn(tree.width / 2, y)).length).toBeLessThan(14);
  });

  it("keeps the ride's light on the lake until that trunk is off the screen", () => {
    const [firstLight] = CAUSEWAY_SCENE.layers;
    const [from, to] = firstLight.fadeOut;

    expect(firstLight.name).toBe('cw-plate-first');
    expect(from).toBeGreaterThanOrEqual(placeOf(CAUSEWAY_DRESS, 'gl-gate-tree'));
    expect(to).toBeLessThan(placeOf(CAUSEWAY_DRESS, 'cw-weir'));
  });

  it('has a bough under the feet of each egret', () => {
    const egrets = GALLOP_DRESS.filter(([, piece]) => piece === 'egret-bolting');

    expect(egrets).toHaveLength(2);
    for (const [offset, , height] of egrets) {
      const bough = [-3, -2, -1, 0, 1, 2, 3].filter((x) =>
        drawn(inTree(offset) + x, walked - height),
      );
      expect(bough.length, `at ${offset}`).toBeGreaterThan(2);
    }
  });
});
