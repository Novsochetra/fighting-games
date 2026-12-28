import { describe, expect, it } from 'vitest';
import { createPainter } from '../../../../../src/render/painter.js';
import { drawEclipseSky } from '../../../../../src/render/scene/eclipse/draw-eclipse-sky.js';
import { horizonShare } from '../../../../../src/render/scene/eclipse/draw-horizon.js';
import { starShare } from '../../../../../src/render/scene/eclipse/draw-stars.js';
import { streakAt, streakRows } from '../../../../../src/render/scene/eclipse/draw-streaks.js';
import { loadEclipse } from '../../../../../src/render/scene/eclipse/load-eclipse.js';
import { placesShown } from '../../../../../src/render/scene/eclipse/places-shown.js';
import { sunOut } from '../../../../../src/render/scene/eclipse/sun-out.js';
import { litRoad } from '../../../../support/lit-road.js';
import { createPixelCanvas } from '../../../../support/pixel-canvas.js';
import { createRecordingContext } from '../../../../support/recording-canvas.js';

const SUN = { x: 118, y: 68 };

function skyOf(scene) {
  const canvas = createPixelCanvas(384, 216);
  const painter = createPainter(canvas.getContext('2d'), createPixelCanvas);
  scene.backdrop.zoneScenes = { byName: {} };
  drawEclipseSky(painter, () => {}, scene);

  return canvas;
}

const sum = ([red, green, blue]) => red + green + blue;

describe('the sun in the open sky', () => {
  it('stands still on the screen wherever the camera is and whatever the time', () => {
    const [first, later] = [0, 340].map((cameraX, i) => {
      const scene = litRoad({ phase: 0.5 });
      scene.cameraX = cameraX;
      scene.game.tickCount += i * 7;

      return skyOf(scene);
    });
    const row = (canvas) =>
      Array.from({ length: 28 }, (_, i) => canvas.pixel(SUN.x - 14 + i, SUN.y));

    expect(row(later)).toEqual(row(first));
  });

  it('is bright under a whole sun, black with a bright ring round it at totality', () => {
    const [whole, gone] = [0, 1].map((phase) => skyOf(litRoad({ phase })));

    expect(sum(whole.pixel(SUN.x, SUN.y))).toBeGreaterThan(740);
    expect(sum(gone.pixel(SUN.x, SUN.y))).toBeLessThan(90);
    expect(sum(gone.pixel(SUN.x, SUN.y - 15))).toBeGreaterThan(600);
  });

  it('is not drawn on a road that asks for none', () => {
    const { context, log } = createRecordingContext({});
    const calls = [];
    drawEclipseSky({ context }, (...layer) => calls.push(layer), { backdrop: { eclipse: null } });

    expect([log, calls]).toEqual([[], []]);
    expect(loadEclipse({ createCanvas: createPixelCanvas }, {})).toBeNull();
  });
});

describe('what comes out as it goes', () => {
  it('is the planets first, then the stars, all in again with the light', () => {
    const { eclipse } = litRoad().backdrop;
    const out = (phase) => eclipse.stars.filter((star) => starShare(star, phase) > 0.5);

    expect(out(0.6)).toEqual([]);
    expect(out(0.8).every(({ planet }) => planet)).toBe(true);
    expect(eclipse.stars.filter(({ planet }) => planet)).toHaveLength(2);
    expect(out(1)).toHaveLength(eclipse.stars.length);
    expect(out(1.4)).toEqual([]);
  });

  it('is the amber round the horizon, whole only when the sun is gone', () => {
    const { horizon } = litRoad().backdrop.eclipse;

    expect([0.5, 0.88, 1, 1.5].map((phase) => horizonShare(horizon, phase))).toEqual([0, 0, 1, 0]);
  });
});

describe('the thin clouds before the sun', () => {
  it('drift slowly and come round again', () => {
    const streak = { x: 40, width: 60, speed: 0.02 };

    expect(streakAt(streak, 100) - streakAt(streak, 0)).toBe(2);
    expect(streakAt({ ...streak, speed: 1 }, 384 + 60 + 60)).toBe(streakAt(streak, 0));
  });

  it('end in steps, never in an upright line', () => {
    const rows = streakRows({ width: 80, rows: 4 }, 3);

    expect(new Set(rows.map(({ x }) => x)).size).toBeGreaterThan(2);
    expect(rows.every(({ width }) => width <= 80)).toBe(true);
  });
});

describe('where the light falls', () => {
  it('leaves the sun out on a ride through a shaft, and only there', () => {
    const scene = litRoad();
    scene.backdrop.rides = { shaft: {}, incline: { openAir: true } };
    const outOn = (exit) => {
      scene.game.stage.exit = exit;

      return sunOut(scene);
    };

    expect(outOn(null)).toBe(1);
    expect(outOn({ phase: 'ride', art: 'shaft' })).toBe(0);
    expect(outOn({ phase: 'ride', art: 'incline' })).toBe(1);
  });

  it('follows the two zones of a ride as each scrolls past', () => {
    const scene = litRoad();
    const ends = { from: { cameraX: 10, screenX: 100 }, to: { cameraX: 500, screenX: 100 } };
    scene.mission.zones = [
      { scene: 'yard', left: 0, right: 400 },
      { scene: 'heart', left: 420, right: 800 },
    ];
    scene.game.stage.exit = {
      phase: 'ride',
      kind: 'lift',
      length: 100,
      brace: 0,
      time: 0,
      ...ends,
    };
    const [left, ahead] = placesShown(scene);

    expect(left).toMatchObject({ cameraX: 10 });
    expect(Math.abs(left.offsetY)).toBe(0);
    expect(ahead.cameraX).toBe(500);
    expect(Math.abs(ahead.offsetY)).toBe(216);
  });
});
