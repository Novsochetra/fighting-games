import { describe, expect, it } from 'vitest';
import { createPainter } from '../../../../../src/render/painter.js';
import {
  drawFloodBack,
  drawFloodBefore,
  drawFloodBehind,
  drawFloodOnWalls,
} from '../../../../../src/render/scene/flood/draw-flood.js';
import { drawnParts, floodArt, namesOf, sketchContext } from '../../../../support/flood-art.js';
import { createFloodGame } from '../../../../support/flood-game.js';

const PLANES = [drawFloodBehind, drawFloodOnWalls, drawFloodBefore, drawFloodBack];

function sceneOf(rise, more = {}) {
  const { game } = createFloodGame(rise);
  const zone = { right: 1152, tiles: { hollows: [], blocks: [] } };

  return {
    game,
    art: floodArt(),
    backdrop: { tiles: { dress: {} } },
    mission: { zones: [zone] },
    cameraX: 100,
    ...more,
  };
}

function contextOf(draw, scene) {
  const context = sketchContext({ a: 2, e: -200, f: 0 });
  draw(createPainter(context), scene);

  return context;
}

const drawnBy = (draw, scene) => namesOf(contextOf(draw, scene));

describe('a flooded road', () => {
  it('draws its water behind the road, before it and far off', () => {
    const [behind, walls, before, back] = PLANES.map((draw) => [
      ...new Set(drawnBy(draw, sceneOf(24))),
    ]);
    expect(behind).toEqual(['behind', 'crest']);
    expect(walls).toEqual([]);
    expect(before.slice(0, 5)).toEqual(['rect', 'body', 'plume', 'glass', 'silk']);
    expect(before.at(-1)).toBe('wade');
    expect(back).toEqual(['back']);
  });

  it('copies the screen once a frame at the most, for what it mirrors', () => {
    const scene = sceneOf(24);
    drawnBy(drawFloodBefore, scene);
    expect(scene.art.drawnOnGlass.filter(({ name }) => name === 'screen')).toHaveLength(1);
  });

  it('leaves the far water out on a ride, where it would hang still in the sky', () => {
    expect(drawnBy(drawFloodBack, sceneOf(24, { riding: true }))).toEqual([]);
  });
});

describe('the foam of a flood', () => {
  it('lies only against the walls that stand over the line, wet to their foot', () => {
    expect(drawnBy(drawFloodOnWalls, sceneOf(6))).toContain('wet');
    const before = contextOf(drawFloodBefore, sceneOf(6));
    expect(namesOf(before)).toContain('lap');

    const froth = drawnParts(before, 'froth');
    expect(froth.length).toBeGreaterThan(0);
    for (const { at } of froth) {
      expect(at[4] >= 364 || at[4] + at[6] <= 300, `froth from ${at[4]}`).toBe(true);
    }
  });

  it('is nowhere on open water', () => {
    expect(drawnBy(drawFloodBefore, sceneOf(24))).not.toContain('froth');
  });
});

describe('a road without a flood', () => {
  it('has nothing drawn for it, nor has one whose pictures are not there', () => {
    const dry = sceneOf(24);
    delete dry.game.terrain.floods;
    for (const draw of PLANES) {
      expect(drawnBy(draw, dry)).toEqual([]);
      expect(drawnBy(draw, sceneOf(24, { art: null }))).toEqual([]);
      expect(drawnBy(draw, sceneOf(24, { art: floodArt([]) }))).not.toContain('body');
    }
  });
});
