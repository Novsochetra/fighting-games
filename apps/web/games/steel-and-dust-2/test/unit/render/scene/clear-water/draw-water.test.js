import { describe, expect, it } from 'vitest';
import { VIEW_WIDTH } from '../../../../../src/config.js';
import { createPainter } from '../../../../../src/render/painter.js';
import * as water from '../../../../../src/render/scene/clear-water/draw-water.js';
import * as silt from '../../../../../src/render/scene/flood/draw-flood.js';
import { placeOf, standingRoad } from '../../../../support/basin-road.js';
import { clearArt } from '../../../../support/clear-art.js';
import { createFloodGame } from '../../../../support/flood-game.js';
import { floodArt, namesOf, sketchContext } from '../../../../support/flood-art.js';

const PLANES = [
  'drawFloodBehind',
  'drawFloodOnWalls',
  'drawFloodBefore',
  'drawFloodBack',
  'drawFloodNear',
];

function sceneAt(zone, block, more = {}) {
  const { mission, terrain } = standingRoad();
  const game = { terrain, fighters: [], tickCount: 40 };

  return {
    ...{ game, mission, art: clearArt(), backdrop: { tiles: { dress: {} } } },
    cameraX: placeOf(mission, zone, block),
    ...more,
  };
}

function drawnBy(draw, scene) {
  const context = sketchContext({ a: 2, e: -scene.cameraX * 2, f: 0 });
  draw(createPainter(context), scene);

  return context;
}

describe('a road whose water is seen into', () => {
  it('lays the face behind the road, and its tint, light and line before it', () => {
    const drawn = PLANES.map((plane) => new Set(namesOf(drawnBy(water[plane], sceneAt(1, 45)))));
    // the face, and the dark edge of the notches beside a basin's walls
    expect([...drawn[0]]).toEqual(['flood', 'rect']);
    expect([...drawn[2]]).toEqual(['pool depth', 'light', 'glass', 'line', 'lap turned', 'lap']);
    expect([...drawn[3], ...drawn[4]]).toEqual([]);
  });

  it('draws each zone with the pictures of its look, and the plain ones where it has none', () => {
    expect(namesOf(drawnBy(water.drawFloodBefore, sceneAt(0, 50)))).toContain('depth');
  });

  it('keeps a frame to a few pictures', () => {
    for (const block of [0, 12, 26, 48]) {
      const count = PLANES.reduce(
        (sum, plane) => sum + drawnBy(water[plane], sceneAt(0, block)).drawn.length,
        0,
      );
      expect(count).toBeLessThan(85);
    }
  });

  it('catches one reflection a frame, however many waters show', () => {
    const scene = sceneAt(0, 45);
    drawnBy(water.drawFloodBefore, scene);
    const panes = [...scene.art.mirrors.values()];
    const caught = () => panes.filter((pane) => pane.caught).length;
    expect(panes.length).toBeGreaterThan(1);
    expect(caught()).toBe(1);
    drawnBy(water.drawFloodBefore, scene);
    expect(caught()).toBe(2);
  });

  it('keeps the reflections it has for a tick, unless the camera goes on', () => {
    const scene = sceneAt(1, 45);
    const catching = ({ tick = 0, on = 0 } = {}) => {
      Object.assign(scene.game, { tickCount: scene.game.tickCount + tick });
      Object.assign(scene, { cameraX: scene.cameraX + on });
      const before = scene.art.mirrored;
      drawnBy(water.drawFloodBefore, scene);

      return scene.art.mirrored !== before;
    };
    while (catching()) {
      // each water's first
    }

    expect(catching({ tick: 1 })).toBe(false);
    expect(catching({ tick: 1 })).toBe(true);
    expect(catching({ on: 4 })).toBe(false);
    expect(catching({ on: 4 })).toBe(true);
  });

  it('lays each reflection in one piece, and none of it before a pillar', () => {
    const scene = sceneAt(1, 45);
    const [from, to] = [55, 57].map((block) => placeOf(scene.mission, 1, block));
    const panes = drawnBy(water.drawFloodBefore, scene).drawn.filter(({ rects }) => rects);
    const spans = panes.flatMap(({ rects }) => rects);
    expect(panes).toHaveLength(1);
    expect(spans.length).toBeGreaterThan(1);
    expect(spans.filter(({ x, width }) => x < to && x + width > from)).toEqual([]);
  });

  it('draws its floor on the walls, and its shoals before the fighters but under its tint', () => {
    const scene = sceneAt(0, 0);
    scene.art.drowned = {
      causeway: { floor: { row: 198, spans: [[0, 256]] }, shoals: [{ x: [60, 90], y: 206 }] },
    };
    const [walls, before] = [water.drawFloodOnWalls, water.drawFloodBefore].map((draw) =>
      namesOf(drawnBy(draw, scene)),
    );
    const isFish = (name) => name.startsWith('fish');
    expect(walls).toContain('floor');
    expect(walls.some(isFish)).toBe(false);
    expect(before.filter(isFish)).toHaveLength(4);
    expect(before.findLastIndex(isFish)).toBeLessThan(before.indexOf('shore'));
  });

  it('shows no face of a zone’s water in a basin that lies lower', () => {
    const scene = sceneAt(0, 45);
    const { floods } = scene.game.terrain;
    const pool = floods.filter(({ basin }) => basin)[4];
    floods[0].level = pool.level - 20;
    const faces = drawnBy(water.drawFloodBehind, scene).drawn.filter(
      ({ at }) => at[5] < pool.level - 16,
    );
    expect(faces.length).toBeGreaterThan(0);
    const over = faces.filter(({ at }) => at[4] < pool.to && at[4] + at[6] > pool.from);
    expect(over).toEqual([]);
  });

  it('shows no face behind what stands in a basin that its scene draws whole', () => {
    // a scene of its own for each, as a reflection caught on one frame shows on the next
    const inPool = (draw, back) => {
      const scene = sceneAt(0, 45);
      const pool = scene.game.terrain.floods.filter(({ basin }) => basin)[4];
      pool.back = back;

      return drawnBy(draw, scene).drawn.filter(
        ({ at }) => at?.length === 8 && at[4] < pool.to && at[4] + at[6] > pool.from,
      ).length;
    };

    expect(inPool(water.drawFloodBehind, true)).toBeGreaterThan(0);
    expect(inPool(water.drawFloodBehind, false)).toBe(0);
    expect(inPool(water.drawFloodBefore, false)).toBe(inPool(water.drawFloodBefore, true));
  });

  it('leaves nothing of itself off the screen’s sides', () => {
    const scene = sceneAt(0, 12);
    const { drawn } = drawnBy(water.drawFloodBefore, scene);
    const strips = drawn.filter(({ at, name }) => name === 'depth' && at.length === 8);
    for (const { at } of strips) {
      expect(at[4]).toBeGreaterThanOrEqual(scene.cameraX - 16);
      expect(at[4] + at[6]).toBeLessThanOrEqual(scene.cameraX + VIEW_WIDTH + 16);
    }
  });
});

describe('a road of silt', () => {
  it('is drawn by the silt water alone', () => {
    const { game, flood } = createFloodGame(8);
    const siltScene = () => ({
      ...{ game, art: floodArt(), backdrop: { tiles: { dress: {} } } },
      ...{ mission: { zones: [] }, cameraX: flood.from },
    });
    for (const plane of PLANES.filter((name) => silt[name])) {
      expect(drawnBy(water[plane], siltScene()).drawn).toEqual(
        drawnBy(silt[plane], siltScene()).drawn,
      );
    }
  });

  it('has nothing drawn for it without a flood', () => {
    const scene = sceneAt(0, 50, { art: null });
    for (const plane of PLANES) {
      expect(drawnBy(water[plane], scene).drawn).toEqual([]);
    }
  });
});
