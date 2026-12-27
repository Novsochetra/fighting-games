import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { VIEW_WIDTH } from '../../../src/config.js';
import { PREAH_KHAN as BACKDROP } from '../../../src/data/backdrops/preah-khan.js';
import { BOAT } from '../../../src/data/boats.js';
import { DECK_DEVIL } from '../../../src/data/deck-devils.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { placeDress } from '../../../src/render/tiles/tile-dress.js';
import { pngSize } from '../../support/png-size.js';

const FOLDER = join(import.meta.dirname, '../../../assets/backdrops/preah-khan');

// the bank is one painting cut into pictures, so all of them start on its first row
const LIP_TOP = 160;

const { boats, terrain, zones } = MISSIONS.find(({ theme }) => theme === 'preahKhan');
const baray = zones.find(({ scene }) => scene === 'baray');

const placed = baray.tiles.dress
  .filter(({ name }) => name.startsWith('bed-li'))
  .map((dress) => {
    const art = BACKDROP.dress[dress.name];
    const image = pngSize(join(FOLDER, `${art.file}.png`));
    const { left, top } = placeDress(dress, { ...art, image }, { terrain });

    return { name: dress.name, left, right: left + image.width, top };
  })
  .sort((first, second) => first.left - second.left);

describe("the dry baray's bank", () => {
  // a piece laid with its foot counted from the wrong floor hangs under the screen, and nobody sees it is gone
  it('has every piece of its lip on the row it was cut for', () => {
    for (const { name, top } of placed) {
      expect(top, name).toBe(LIP_TOP);
    }
  });

  it("is broken all the way from the stage to the landing's foot, by pieces that leave no gap of the drawer's", () => {
    let reached = baray.left + 88;
    for (const { name, left, right } of placed) {
      expect(left, name).toBeLessThanOrEqual(reached);
      reached = Math.max(reached, right);
    }

    expect(reached).toBeGreaterThanOrEqual(baray.left + 1448);
  });
});

describe('the last water', () => {
  // Bug: two buffaloes lay on the bull's own line there, and he walked through both.
  it('has no beast where the bull wades, only one far off that he passes', () => {
    const { wallow } = boats.find(({ kind }) => kind === 'elephant');
    const inHisWay = baray.tiles.dress.filter(
      ({ x, name }) => /^(ox|buffalo)-/.test(name) && x > wallow.from - 80 && x < wallow.to + 80,
    );
    const far = BACKDROP.scenes.baray.layers.find(({ name }) => name === 'baray/buffalo-far');

    expect(inHisWay).toEqual([]);
    expect(far.parallax).toBeLessThan(0.8);
  });
});

describe('the great head', () => {
  // the camera's offset as the nose of its left face comes in on the right, on which column of the screen the hero rides, and
  // how far right of its foot a devil's crown reaches
  const [NOSE_COMES_IN, HERO_STANDS, CROWN] = [900, 161, 28];

  // Bug: the second devil set out so late that its crown lay over the profile. A devil goes left faster than the far head.
  it('has the last dust devil left of its face by the time the face comes in', () => {
    const { at, drift } = baray.dustDevils.at(-1);
    const ticks = (NOSE_COMES_IN - (at - baray.left - HERO_STANDS)) / BOAT.speed;
    const foot = VIEW_WIDTH + DECK_DEVIL.out - ticks * (BOAT.speed - drift);

    expect(foot + CROWN).toBeLessThan(VIEW_WIDTH);
  });
});
