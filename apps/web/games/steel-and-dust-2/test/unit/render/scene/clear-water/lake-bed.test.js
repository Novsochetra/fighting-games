import { describe, expect, it } from 'vitest';
import {
  bedOf,
  drawFloor,
  drawThings,
} from '../../../../../src/render/scene/clear-water/lake-bed.js';
import { clearArt } from '../../../../support/clear-art.js';
import { sketchContext } from '../../../../support/flood-art.js';

const LEFT = 1000;
const JAR = [100, 'jar', 216];
const STEMS = [220, 'stems', 210, 'behind'];

const mission = { zones: [{ scene: 'pools', left: LEFT }] };
const pieces = {
  jar: { ready: true, image: { name: 'jar', width: 40, height: 20 } },
  stems: {
    ready: true,
    period: 10,
    frames: ['stems', 'stems bent'].map((name) => ({
      ready: true,
      image: { name, width: 20, height: 30 },
    })),
  },
};

const lookAt = (flood, drowned, { cameraX = LEFT, tick = 0 } = {}) => {
  const art = { ...clearArt(), drowned: { pools: drowned } };

  return { bed: bedOf(flood, { art, mission }), art, pieces, cameraX, tick };
};

function shown(draw, flood, look) {
  const context = sketchContext();
  draw(context, flood, look);

  return context.drawn;
}

describe('what lies under a water', () => {
  it('is the set of its scene, with what the zone names besides', () => {
    const flood = { zone: 0, drowned: { things: [STEMS] } };
    const { bed } = lookAt(flood, { things: [JAR], floor: { row: 198, spans: [[0, 128]] } });
    expect(bed.things).toEqual([JAR, STEMS]);
    expect(bed.floor.row).toBe(198);
    expect(bed.left).toBe(LEFT);
  });

  it('is nothing in a scene that has none', () => {
    const flood = { zone: 0 };
    const look = lookAt(flood, undefined);
    expect(shown(drawFloor, flood, look)).toEqual([]);
    expect(shown(drawThings, flood, look)).toEqual([]);
  });

  it('stands with its foot on its row, its middle at its place', () => {
    const flood = { zone: 0 };
    expect(shown(drawThings, flood, lookAt(flood, { things: [JAR] }))).toMatchObject([
      { name: 'jar', at: [LEFT + 80, 196] },
    ]);
  });

  it('is drawn past the piers only where it is said to lie there', () => {
    const flood = { zone: 0 };
    const look = lookAt(flood, { things: [JAR, STEMS] });
    const names = (more) =>
      shown(drawThings, flood, { ...look, ...more }).map(({ name }) => name.split(' ')[0]);
    expect(names({})).toEqual(['jar']);
    expect(names({ behind: true })).toEqual(['stems']);
  });

  it('sways, and is not drawn off the screen', () => {
    const flood = { zone: 0 };
    const at = (tick, cameraX) => {
      const look = lookAt(flood, { things: [[220, 'stems', 210]] }, { tick, cameraX });

      return shown(drawThings, flood, look).map(({ name }) => name);
    };

    expect(new Set([...at(0), ...at(10)])).toEqual(new Set(['stems', 'stems bent']));
    expect(at(0, LEFT + 400)).toEqual([]);
  });
});

describe('the floor of a water', () => {
  it('is drawn only in its spans, with the light on its stones', () => {
    const flood = { zone: 0 };
    const look = lookAt(flood, { floor: { row: 198, spans: [[128, 256]] } });
    const drawn = shown(drawFloor, flood, look);
    const floor = drawn.filter(({ name }) => name === 'floor');
    expect(Math.min(...floor.map(({ at }) => at[4]))).toBeGreaterThanOrEqual(LEFT + 128);
    expect(Math.max(...floor.map(({ at }) => at[4] + at[6]))).toBeLessThanOrEqual(LEFT + 256);
    expect(drawn.find(({ name }) => name === 'floor light').blend).toBe('lighter');
    expect(drawn.every(({ at }) => at.every(Number.isFinite))).toBe(true);
  });

  it('comes up out of deep water and goes down again where it fades, and leaves the rest as it was', () => {
    const flood = { zone: 0 };
    const context = { ...sketchContext(), globalAlpha: 1 };
    const shades = [];
    context.drawImage = (image, ...at) => shades.push({ left: at[4], alpha: context.globalAlpha });
    const floor = { row: 198, spans: [[0, 256]], fades: 64 };
    drawFloor(context, flood, lookAt(flood, { floor }));

    shades.sort((first, second) => first.left - second.left);
    const alphaAt = (offset) => shades.findLast(({ left }) => left <= LEFT + offset).alpha;
    expect(alphaAt(1)).toBeLessThan(0.05);
    expect(alphaAt(32)).toBeCloseTo(0.5, 1);
    expect(alphaAt(190)).toBe(1);
    expect(alphaAt(224)).toBeCloseTo(0.5, 1);
    expect(alphaAt(255)).toBeLessThan(0.05);
    expect(context.globalAlpha).toBe(1);
  });

  it('is as faint as the lake over it is deep, and what stands on it with it', () => {
    const flood = { zone: 0 };
    const look = lookAt(flood, { things: [JAR], floor: { row: 198, spans: [[0, 256]] } });
    const alphas = (draw, clear) =>
      new Set(shown(draw, flood, { ...look, clear }).map(({ alpha }) => alpha));

    for (const draw of [drawFloor, drawThings]) {
      expect(alphas(draw, undefined)).toEqual(new Set([1]));
      expect(alphas(draw, 0.25)).toEqual(new Set([0.25]));
    }
  });

  it('goes by under a gallop slower than its water, its things coming round again', () => {
    const drowned = {
      ...{ drifts: 0.5, loop: 512, things: [JAR] },
      floor: { row: 198, spans: [[0, 2000]] },
    };
    const spots = (slide) => {
      const flood = { zone: 0, slide };

      return shown(drawThings, flood, lookAt(flood, drowned)).map(({ at }) => at[0] - LEFT);
    };

    expect(spots(0)).toEqual([80]);
    expect(spots(-60)).toEqual([50]);
    expect(spots(-1024)).toEqual([80]);
  });
});
