import { describe, expect, it } from 'vitest';
import { GROUND_Y } from '../../../src/config.js';
import { MISSIONS, MISSION_SPECS } from '../../../src/data/missions/index.js';
import { readPngAlpha } from '../../support/png-alpha.js';

const PICTURES = new URL('../../../assets/backdrops/preah-khan/', import.meta.url);
const picture = (name) => readPngAlpha(new URL(`${name}.png`, PICTURES));

const at = MISSIONS.findIndex(({ theme }) => theme === 'preahKhan');
const { zones } = MISSION_SPECS[at];
const zoneNamed = (label) => zones.find((zone) => zone.label === label);

// the box of what `whole` has and `bare` has not, [left, right) and the row under it
function boxOf(whole, bare = { alpha: () => 0 }) {
  const [columns, rows] = [[], []];
  for (let y = 0; y < whole.height; y++) {
    for (let x = 0; x < whole.width; x++) {
      if (whole.alpha(x, y) && !bare.alpha(x, y)) {
        columns.push(x);
        rows.push(y);
      }
    }
  }

  return {
    left: Math.min(...columns),
    right: Math.max(...columns) + 1,
    bottom: Math.max(...rows) + 1,
  };
}

const loaded = picture('gallery/hoist-loaded');
const crate = boxOf(loaded, picture('gallery/hoist-empty'));
const pulley = (crate.left + crate.right) / 2 - loaded.width / 2;

describe("the raiders' hoists, as their numbers and their pictures say", () => {
  it('drops the crate he strikes loose from the very place it is painted at', () => {
    const [crane] = zoneNamed('The Fallen Galleries').timberProps;

    // to a pixel, as its outline runs one round it
    expect(Math.abs(crane.drop - pulley)).toBeLessThanOrEqual(1);
    expect(Math.abs(crane.rise - (loaded.height - crate.bottom))).toBeLessThanOrEqual(1);
  });

  it('holds its load over the wall under its own pulley, and high enough to clear the roof', () => {
    const wall = zoneNamed('The Outer Wall');
    const [load] = wall.fallingBlocks;
    const [middle] = wall.dress.find(([, name]) => name === 'painted-hoist');
    const [hoist, hook] = [picture('wall/painted-hoist'), picture('wall/painted-hook')];
    const roof = Math.max(...wall.platforms.filter(({ bare }) => bare).map(({ top }) => top));

    const rope = boxOf(hook);
    const beam = boxOf({ ...hoist, height: 8 });
    const pulleyOnBeam = load.at - middle + hoist.width / 2;

    // the rope is drawn from the middle of the stone it holds
    expect(Math.abs((rope.left + rope.right - hook.width) / 2)).toBeLessThanOrEqual(2);
    expect(pulleyOnBeam).toBeGreaterThan(beam.left);
    expect(pulleyOnBeam).toBeLessThan(beam.right);
    expect(load.foot).toBeGreaterThan(roof);
    expect(MISSIONS[at].fallingBlocks[0].ceiling).toBeLessThan(GROUND_Y - load.foot);
  });

  it('leaves a step as wide and as high as the crate that is painted there', () => {
    const [{ size }] = zoneNamed('The Outer Wall').fallingBlocks;
    const { width, height } = picture('wall/painted-block');

    expect(size).toEqual([width, height]);
  });
});
