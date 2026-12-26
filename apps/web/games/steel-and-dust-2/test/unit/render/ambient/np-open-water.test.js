import { describe, expect, it } from 'vitest';
import { leaper } from '../../../../src/data/backdrops/neak-pean-air-water.js';
import { drawNpLife } from '../../../../src/render/scene/ambient/np-life.js';
import { pictureRecorder, picturesOf } from '../../../support/picture-recorder.js';

const LINE = 172;
const POOL = { from: 0, to: 1152, level: LINE, lake: true };
const sprites = picturesOf({ 'air-leap-up': [14, 14], 'air-splash-0': [16, 8] });

// a road whose ground lies deep under one water, but for what a test stands in it
function road({ ground = 260, wall, platforms = [], hollows = [] } = {}) {
  const heights = new Int16Array(1153).fill(ground);
  if (wall) {
    heights.fill(wall.top, wall.from, wall.to);
  }

  return {
    terrain: { heights, platforms, water: [POOL] },
    mission: { zones: [{ left: 0, tiles: { hollows } }] },
    boats: [],
  };
}

function leapsAt(game) {
  const { painter, drawn } = pictureRecorder();
  const movers = leaper(100, LINE, { span: 24 });
  drawNpLife(painter, { effect: { movers }, tick: 0, cameraX: 0, sprites, game });

  return drawn.length;
}

describe('a fish that leaps in Neak Pean', () => {
  it('leaps over open water', () => {
    expect(leapsAt(road())).toBeGreaterThan(0);
  });

  it('never leaps before masonry that stands out of the water', () => {
    expect(leapsAt(road({ wall: { from: 118, to: 140, top: 140 } }))).toBe(0);
  });

  it('never leaps through a deck, or under one its arc would reach', () => {
    expect(leapsAt(road({ platforms: [{ x: 90, y: LINE - 12, width: 60 }] }))).toBe(0);
    expect(leapsAt(road({ platforms: [{ x: 90, y: LINE - 80, width: 60 }] }))).toBeGreaterThan(0);
  });

  it('leaps under an arch that stands clear over its arc, and not under a low one', () => {
    const wall = { from: 0, to: 300, top: 120 };
    const arch = (bottom) => [{ from: 0, to: 300, bottom, floor: 260 }];

    expect(leapsAt(road({ wall, hollows: arch(130) }))).toBeGreaterThan(0);
    expect(leapsAt(road({ wall, hollows: arch(164) }))).toBe(0);
  });

  it('stays down where no water stands at its row', () => {
    const game = road();
    game.terrain.water = [];

    expect(leapsAt(game)).toBe(0);
  });
});
