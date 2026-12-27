import { describe, expect, it } from 'vitest';
import { WALL_RIDES } from '../../../../src/data/backdrops/preah-khan-wall-rides.js';
import { STREWN } from '../../../../src/data/stone-breaks.js';
import { VIEW_HEIGHT } from '../../../../src/config.js';
import { drawStrewn, drawStruck, strikesOf } from '../../../../src/render/ride/stone-strikes.js';

const { pkFall } = WALL_RIDES;
const FLOOR = 120;
const terrain = { heights: Array.from({ length: 400 }, () => FLOOR), platforms: [] };
const travel = VIEW_HEIGHT + pkFall.shaft.height;
const { each } = pkFall.breaks.stones;

const rideOf = () => ({
  kind: 'fall',
  art: 'pkFall',
  time: 0,
  brace: 48,
  length: 150,
  midFloor: 120,
  from: { cameraX: 0, screenX: 300, floor: 184 },
  to: { cameraX: 0, screenX: 24, floor: FLOOR },
});

const picture = (name) => ({ image: { name, width: 192, height: 240 }, ready: true });

function strewnAt(ticksAfter, { cameraX = 0 } = {}) {
  const lying = [];
  const painter = {
    context: {
      drawImage: (image, ...args) => lying.push({ image: image.name, foot: args[5] + args[7] }),
      fillRect: () => {},
    },
  };
  const backdrop = {
    rides: { pkFall },
    fallingBlocks: { chunks: 'roof-chunks' },
    zoneScenes: { fx: { 'roof-chunks': picture('roof-chunks') } },
  };
  const stage = { strewn: { ride: rideOf(), at: 1000 } };
  const game = { tickCount: 1000 + ticksAfter, terrain, stage };
  drawStrewn(painter, { game, backdrop, mission: { shallows: [] }, cameraX });

  return lying;
}

describe('the stones that come down with him through a broken floor', () => {
  it('all strike the zone ahead before he lands, each on its floor', () => {
    const struck = strikesOf(each, { ride: rideOf(), travel, terrain });

    expect(struck).toHaveLength(each.length);
    expect(struck.every(({ floor }) => floor === FLOOR)).toBe(true);
    expect(struck.every(({ time }) => time < rideOf().length)).toBe(true);
  });

  it('each break into pieces the sheet has', () => {
    expect(each.filter(({ leaves }) => !STREWN[leaves])).toEqual([]);
  });

  it('leave pieces that lie on the floor, seconds after', () => {
    const lying = strewnAt(300);

    expect(lying.length).toBeGreaterThanOrEqual(each.length);
    expect(lying.every(({ image, foot }) => image === 'roof-chunks' && foot === FLOOR)).toBe(true);
  });

  // Bug: the dust of the leftmost stone lay on the hall's outer wall, cut by nothing.
  it('raise dust off the floor alone, none of it on the wall beside it', () => {
    const lying = [];
    const context = { drawImage: (image, ...args) => lying.push([image.name, args[4]]) };
    const fx = { 'stone-burst-2': { image: { name: 'dust', width: 96, height: 48 } } };
    const scene = { game: {}, mission: {}, backdrop: { zoneScenes: { fx } } };
    const strike = (x) => ({ stone: { leaves: 'petal' }, time: 0, x, floor: FLOOR });
    drawStruck(context, { struck: [strike(30), strike(200)], time: 12, scene, from: 22 });

    expect(lying).toEqual([
      ['dust', 22],
      ['dust', 152],
    ]);
  });

  it('are not drawn once he has left them far behind', () => {
    expect(strewnAt(300, { cameraX: 900 })).toEqual([]);
  });
});
