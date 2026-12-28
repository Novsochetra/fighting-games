import { describe, expect, it, vi } from 'vitest';
import { VIEW_HEIGHT, VIEW_WIDTH } from '../../../../src/config.js';
import { drawFighters } from '../../../../src/render/draw-fighters.js';
import { createPainter } from '../../../../src/render/painter.js';
import {
  bandLook,
  drawArrivingFronts,
  drawBandFronts,
  drawRideFronts,
  drawZoneBand,
} from '../../../../src/render/ride/zone-band.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

// a band's scene is the whole zone's drawing, which these tests leave out: they look at its clip
vi.mock('../../../../src/render/draw-scene.js', async (importOriginal) => ({
  ...(await importOriginal()),
  drawScene: vi.fn(),
}));

vi.mock('../../../../src/render/draw-fighters.js', async (importOriginal) => ({
  ...(await importOriginal()),
  drawFighters: vi.fn(),
}));

const image = (name) => ({ width: 400, height: 40, recordingId: () => `img(${name})` });
const front = (name, parallax, offsetY = 176) => ({
  name,
  parallax,
  offsetY,
  ready: true,
  image: image(name),
});
const zoneScenes = {
  byName: {
    terrace: {
      layers: [],
      fronts: [front('grass', 1.3), front('leaves', 1.2, -40), front('crane', 1)],
    },
  },
};
const mission = { length: 3000, zones: [{ left: 0, right: 1152, scene: 'terrace' }] };
const zoom = { time: 0, duration: 1, amount: 0, x: 0, y: 0 };
const camera = { shakeTime: 0, kickX: 0, kickY: 0, zoom };
const scene = { game: { tickCount: 0, camera }, backdrop: { zoneScenes }, mission };

function sceneWithHangingRoots() {
  const roots = { ...front('roots', 1.2), hang: { to: 110, amount: 4, period: 440 } };
  const byName = { terrace: { layers: [], fronts: [front('grass', 1.3), roots] } };

  return { ...scene, backdrop: { zoneScenes: { byName } } };
}

function drawn(draw) {
  const { context, log } = createRecordingContext(null);
  draw(createPainter(context));

  return log;
}

// the rows the screen is shifted down by before each front is laid
function frontRows(log) {
  let row = null;
  const rows = {};
  for (const entry of log) {
    if (entry.startsWith('setTransform(')) {
      row = Number(entry.slice(13, -1).split(',')[5]) / 2;
    } else if (entry.startsWith('drawImage(img(')) {
      rows[entry.slice('drawImage(img('.length, entry.indexOf(')'))] = row;
    }
  }

  return rows;
}

const ZONES = [false, true];

describe('the zones at the two ends of a ride', () => {
  const looks = (art) => ZONES.map((isAhead) => bandLook(art, { isAhead, cutLine: 40 }));

  it('are each cut at the line the ride gives them, or not at all', () => {
    expect(looks({}).map(({ cutLine }) => cutLine)).toEqual([40, 40]);
    expect(bandLook({}, { isAhead: false, cutLine: null }).cutLine).toBeNull();
  });

  // Bug: the raider on the bed rolls under the Gallery Roofs was there all at once as the hero landed
  it('show who waits in the zone ahead on the way to it', () => {
    expect(looks(null).map(({ waiting }) => waiting)).toEqual([false, true]);
  });
});

describe("the zone left's fronts on a ride", () => {
  it('sink with its band, every one of them', () => {
    const log = drawn((painter) => drawBandFronts(painter, { scene, cameraX: 0, offsetY: 40 }));

    expect(frontRows(log)).toEqual({ grass: 40, leaves: 40, crane: 40 });
  });

  it('leave the hanging ones out where only what stands is to sink', () => {
    const band = { scene: sceneWithHangingRoots(), cameraX: 0, offsetY: 40, riding: 'standing' };
    const log = drawn((painter) => drawBandFronts(painter, band));

    expect(frontRows(log)).toEqual({ grass: 40 });
  });

  it('are not drawn once the band is two screens away', () => {
    const log = drawn((painter) => drawBandFronts(painter, { scene, cameraX: 0, offsetY: 432 }));

    expect(log.some((entry) => entry.startsWith('drawImage('))).toBe(false);
  });
});

describe("the zone ahead's near fronts at the end of a ride", () => {
  const arriving = (time) =>
    drawn((painter) =>
      drawArrivingFronts(painter, {
        scene,
        ride: { time, length: 420 },
        zone: { cameraX: 0, offsetY: -2 },
      }),
    );

  it("are not drawn before the ride's last 30 ticks", () => {
    expect(arriving(380).some((entry) => entry.startsWith('drawImage('))).toBe(false);
  });

  it("come in from the screen's edges, the nearest only: grass from below, leaves from above", () => {
    expect(frontRows(arriving(390))).toEqual({ grass: -2 + 48, leaves: -2 - 72 });
    expect(frontRows(arriving(405))).toEqual({ grass: -2 + 24, leaves: -2 - 36 });
    expect(frontRows(arriving(420))).toEqual({ grass: -2, leaves: -2 });
  });
});

describe('an arriving band under open sky', () => {
  it("is cut at the line its ride gives it, the shaft's painting carrying on under it", () => {
    const band = { view: {}, scene, cameraX: 0, offsetY: -40, openAir: true, cutLine: 200 };

    const log = drawn((painter) => drawZoneBand(painter, band));

    const clip = log.findIndex((entry) => entry === 'clip()');
    const [, top, width, height] = log[clip - 1].slice(5, -1).split(',').map(Number);
    expect(top + height).toBe(200);
    expect(width).toBe(VIEW_WIDTH);
    expect(height).toBeGreaterThan(VIEW_HEIGHT * 2);
  });

  it('is not cut at all without a line', () => {
    const band = { view: {}, scene, cameraX: 0, offsetY: -40, openAir: true };

    const log = drawn((painter) => drawZoneBand(painter, band));

    expect(log).not.toContain('clip()');
  });
});

describe('who waits in the zone ahead', () => {
  const boss = { side: 'enemy' };
  const fighters = [{ side: 'player' }, { side: 'enemy', onRide: true }, boss];
  const band = { view: {}, cameraX: 0, offsetY: -40, openAir: true, waiting: true };

  it('is drawn in its band, without whoever rides or a second copy of the loot', () => {
    const game = { ...scene.game, fighters, loot: [1], chests: [2] };
    drawn((painter) => drawZoneBand(painter, { ...band, scene: { ...scene, game } }));

    expect(drawFighters).toHaveBeenCalledTimes(1);
    expect(drawFighters.mock.calls[0][1].game).toMatchObject({
      fighters: [boss],
      loot: [],
      chests: [],
    });
  });
});

describe("the fronts at a ride's two ends", () => {
  const zones = [
    { cameraX: 0, offsetY: 0 },
    { cameraX: 0, offsetY: -300 },
  ];
  const at = (time, carryFronts, { shown = scene, left = zones[0] } = {}) =>
    drawn((painter) =>
      drawRideFronts(painter, {
        scene: shown,
        ride: { time, brace: 20, length: 420 },
        art: { carryFronts },
        zones: [left, zones[1]],
      }),
    );

  it('stay out of a ride that does not ask for them', () => {
    expect(at(5, undefined)).toEqual([]);
  });

  it('go with the zone left', () => {
    expect(frontRows(at(200, true))).toEqual({ grass: 0, leaves: 0, crane: 0 });
  });

  it('go with the zone left but for what hangs, for one that carries only what stands', () => {
    expect(frontRows(at(200, true, { shown: sceneWithHangingRoots() }))).toEqual({
      grass: 0,
      roots: 0,
    });
    expect(frontRows(at(200, 'standing', { shown: sceneWithHangingRoots() }))).toEqual({
      grass: 0,
    });
  });

  it('go at a speed of their own, by whole rows, where only the zone left has any', () => {
    const own = { speed: 1.3, arriving: false };
    const from = (offsetY) => frontRows(at(420, own, { left: { cameraX: 0, offsetY } }));

    expect(from(-30)).toEqual({ grass: -39, leaves: -39, crane: -39 });
    expect(from(-31)).toEqual({ grass: -40, leaves: -40, crane: -40 });
  });

  it('are shaken out of sight while the ride braces, for one that clears them', () => {
    expect(frontRows(at(10, 'clear'))).toEqual({ grass: 30, leaves: -30 });
    expect(frontRows(at(20, 'clear'))).toEqual({});
  });
});
