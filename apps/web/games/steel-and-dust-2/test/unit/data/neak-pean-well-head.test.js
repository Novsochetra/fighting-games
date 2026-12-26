import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import { CLOSES, OPENS } from '../../../src/data/backdrops/neak-pean-well-head.js';
import { NP_WELL } from '../../../src/data/backdrops/neak-pean-well.js';
import { CONDUIT_EXIT } from '../../../src/data/missions/specs/25-neak-pean-exits.js';
import { carrierBob, rideLayout } from '../../../src/render/ride/ride-layout.js';
import { isInTicks } from '../../../src/render/ride/shaft-windows.js';
import { readPngAlpha } from '../../support/png-alpha.js';

const folder = fileURLToPath(new URL('../../../assets/backdrops/neak-pean/', import.meta.url));
const alphaOf = (name) => readPngAlpha(`${folder}${name}.png`);
// the raft's picture on the island's screen: its left side, its deck, and its jars' foot under that
const RAFT = { left: 19, deck: 136, jars: 27 };
// the lake's line on the island's screen, and the columns of the first arch there
const LINE = 168;
const ARCH = [38, 82];
const RIM_TICK = CONDUIT_EXIT.ride - CONDUIT_EXIT.rests;

const rideAt = (time) => ({ ...CONDUIT_EXIT, time, length: CONDUIT_EXIT.ride });
const layoutAt = (time) => rideLayout(rideAt(time), NP_WELL);
const named = (name) => NP_WELL.shaft.layers.find((layer) => layer.name === `ride/np-${name}`);
const shownAt = (time) => NP_WELL.shaft.layers.filter((layer) => isInTicks(layer, layoutAt(time)));

const isFace = ({ name = '' }) => /np-well-(sinks-\d|face)$/.test(name);
const facesAt = (time) => shownAt(time).filter(isFace);
const facesOf = (...times) => times.flatMap(facesAt);

function topOf(layer, time) {
  return layoutAt(time).scroll - layer.from - alphaOf(layer.name).height;
}

describe('the head of the old well on the island', () => {
  it('stands on the shaft it goes on from, over its joint', () => {
    const drum = named('well-drum');
    const foot = topOf(drum, RIM_TICK) + alphaOf(drum.name).height;

    expect(foot).toBeGreaterThanOrEqual(216 + 4);
  });

  it('holds water under the raft in every frame till the water itself hides it', () => {
    for (const time of [470, 500, 530, CLOSES - 1]) {
      const shown = shownAt(time).map(({ name }) => name);

      expect(shown, `tick ${time}`).toContain('ride/np-column-0');
      expect(shown, `tick ${time}`).toContain('ride/np-well-drum');
    }
  });

  it('stands in broken courses at both sides of its water, no side a ruled line', () => {
    const jambs = named('well-jambs');
    const { alpha, width } = alphaOf(jambs.name);
    const rows = Array.from({ length: 50 }, (_, i) => 40 + i);
    const reach = (row, from, step) => {
      let x = from;
      while (alpha(x, row) === 0) {
        x += step;
      }

      return x;
    };
    const middle = Math.floor(width / 2);

    expect(topOf(jambs, 500)).toBe(topOf(named('well-drum'), 500));
    for (const step of [-1, 1]) {
      expect(new Set(rows.map((row) => reach(row, middle, step))).size).toBeGreaterThan(4);
    }
  });

  it('is closed over the jars from the moment the sheet of water covers it', () => {
    for (let time = CLOSES; time < CONDUIT_EXIT.ride; time++) {
      const fronts = facesAt(time);
      expect(fronts, `tick ${time}`).toHaveLength(1);
      expect(topOf(fronts[0], time)).toBeLessThanOrEqual(RAFT.deck);
    }

    // once the drum's rim is under them the jars' feet are seen through the arches, as the raft lies there
    for (const front of facesOf(CLOSES, CLOSES + 4)) {
      const { alpha } = alphaOf(front.name);
      for (let x = RAFT.left; x < RAFT.left + 106; x++) {
        for (let row = 0; row < RAFT.jars; row++) {
          expect(alpha(x - front.x, row), `${front.name} ${x}, ${row}`).toBe(255);
        }
      }
    }
  });

  it('lets the drum down out of the arches while the water still falls, and leaves them open', () => {
    const stoneInArch = (time) => {
      const [front] = facesAt(time);
      const { alpha, height } = alphaOf(front.name);
      const under = LINE - RAFT.deck;
      let stone = 0;
      for (let x = ARCH[0]; x < ARCH[1]; x++) {
        for (let row = under; row < height; row++) {
          stone += alpha(x - front.x, row) > 0 ? 1 : 0;
        }
      }

      return stone;
    };
    const left = [CLOSES, CLOSES + 8, CLOSES + 16, OPENS].map(stoneInArch);

    expect(left).toEqual([...left].sort((first, second) => second - first));
    expect(left[0]).toBeGreaterThan(1000);
    expect(left.at(-1)).toBe(0);
    expect(shownAt(OPENS - 1).some(({ name }) => name.includes('overflow'))).toBe(true);
    expect(OPENS).toBeLessThan(CONDUIT_EXIT.ride - 15);
  });

  it('runs over from before the raft is up till after, one look at a time', () => {
    const looks = (time) => shownAt(time).filter(({ name }) => name.includes('overflow'));

    expect(looks(RIM_TICK - 30)).toHaveLength(0);
    for (let time = RIM_TICK - 20; time < CONDUIT_EXIT.ride; time++) {
      expect(looks(time), `tick ${time}`).toHaveLength(1);
    }
  });

  it('lifts the raft on the swell and lets it bob twice before the hero steps off', () => {
    const bobs = Array.from({ length: CONDUIT_EXIT.ride - 545 }, (_, i) =>
      carrierBob(NP_WELL.carrier.bob, 545 + i),
    );
    const lifts = bobs.filter((bob, i) => bob < 0 && (bobs[i - 1] ?? 0) >= 0);

    expect(Math.min(...bobs)).toBeLessThanOrEqual(-3);
    expect(lifts).toHaveLength(2);
    expect(bobs.at(-1)).toBe(0);
  });
});
