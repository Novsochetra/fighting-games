import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import { GROUND_Y, RENDER_SCALE, VIEW_HEIGHT } from '../../../src/config.js';
import { LAKE_PROP_SETS } from '../../../src/data/lake-prop-sets.js';
import { LAKE_SPRITES } from '../../../src/data/lake-sprites.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { PLATFORM_SPRITES } from '../../../src/data/platform-sprites.js';
import { PROP_SPRITES } from '../../../src/data/prop-sprites.js';
import { pngSize } from '../../support/png-size.js';

const KULEN = MISSIONS.find((mission) => mission.name === 'Phnom Kulen');
const sizeOf = (file) =>
  pngSize(fileURLToPath(new URL(`../../../assets/sprites/${file}`, import.meta.url)));
const decksOf = (label) => {
  const zone = KULEN.zones.find((one) => one.label === label);

  return KULEN.terrain.platforms
    .filter(({ x }) => x >= zone.left && x < zone.right)
    .map(({ kind }) => kind);
};

describe('Phnom Kulen, as the notes from the map tour found it', () => {
  it('lays carved sandstone decks on the river and no bright bamboo anywhere', () => {
    expect(new Set(decksOf('River of Lingas'))).toEqual(new Set(['lingaslab']));
    expect(decksOf('Waterfall Climb')).toEqual(['oldtimber', 'logdeck', 'mossledge', 'oldtimber']);
    expect(PLATFORM_SPRITES.bamboo).toBeUndefined();
  });

  it("draws the barricade at the fighters' density, not too coarse to read", () => {
    expect(LAKE_SPRITES[LAKE_PROP_SETS.kulen.fence].density).toBe(RENDER_SCALE);
  });

  it("keeps the foot of the dam's water on the screen", () => {
    const dam = KULEN.props.find(({ kind }) => kind === 'kulenDam');
    const { file, feetY } = PROP_SPRITES.kulenDam;
    const foot = dam.y + (sizeOf(`props/${file}`).height - feetY) / RENDER_SCALE;

    expect(foot).toBeGreaterThan(GROUND_Y);
    expect(foot).toBeLessThanOrEqual(VIEW_HEIGHT);
  });
});
