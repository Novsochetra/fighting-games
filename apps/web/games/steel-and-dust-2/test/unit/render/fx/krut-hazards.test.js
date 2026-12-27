import { describe, expect, it } from 'vitest';
import { KRUT_FX_SPRITES } from '../../../../src/data/fx-sprites-krut.js';
import { KRUT_HAZARD_DRAWERS, drawKrutFeather } from '../../../../src/render/fx/krut-hazards.js';
import { drawKrutShadow } from '../../../../src/render/fx/krut-shadow.js';

const NAMES = Object.keys(KRUT_FX_SPRITES);

// the pictures drawn, by name and by the frame taken from each
function drawnBy(draw) {
  const drawn = [];
  const clips = [];
  const context = {
    save() {},

    restore() {},

    translate() {},

    scale() {},

    beginPath() {},

    rect: (left, _top, width) => clips.push([left, left + width]),

    clip() {},

    drawImage: (image, sx) => drawn.push([image.name, sx / KRUT_FX_SPRITES[image.name].frameWidth]),
  };
  const sheets = {
    images: Object.fromEntries(NAMES.map((name) => [name, { name }])),
    ready: Object.fromEntries(NAMES.map((name) => [name, true])),
    tints: null,
  };
  const grains = [];
  const painter = { context, alpha() {}, use: () => painter };
  painter.rect = (x) => grains.push(x);
  draw(painter, sheets);

  return { drawn, grains, clips };
}

describe('his shadow over a hero', () => {
  const gathering = (time) =>
    drawnBy((painter, sheets) =>
      drawKrutShadow(painter, { x: 50, y: 184, time, life: 80, gather: {} }, sheets),
    );

  it('is wide, then narrower, then small as he comes down', () => {
    const seen = [0, 40, 75].flatMap((time) => gathering(time).drawn);

    expect(seen.map(([name]) => name)).toEqual([
      'krutShadowLarge',
      'krutShadowMiddle',
      'krutShadowClose',
    ]);
  });

  it('rolls grains of sand out to both sides, more of them the nearer he is', () => {
    const [far, near] = [2, 76].map((time) => gathering(time).grains);

    expect(near.length).toBeGreaterThan(far.length * 2);
    expect(near.some((x) => x < 40) && near.some((x) => x > 60)).toBe(true);
  });
});

describe('a feather in the air', () => {
  it('is drawn anew at each slant, never turned: diving, level and climbing', () => {
    const frameAt = (angle) =>
      drawnBy((painter, sheets) =>
        drawKrutFeather(painter, { x: 50, y: 90, angle, direction: 1 }, sheets),
      ).drawn[0][1];
    expect([Math.PI / 2, Math.PI / 4, 0, -Math.PI / 2].map(frameAt)).toEqual([0, 3, 6, 12]);
  });
});

describe('a feather in the paving', () => {
  it('quivers, each lean once, then stands still, and quivers again before it comes apart', () => {
    const frameAt = (time) =>
      drawnBy((painter, sheets) =>
        KRUT_HAZARD_DRAWERS.krutFeatherStuck(painter, { x: 50, y: 184, time, life: 280 }, sheets),
      ).drawn[0][1];

    expect([0, 4, 8, 12, 16, 60].map(frameAt)).toEqual([0, 1, 2, 3, 4, 4]);
    expect([265, 272, 279].map(frameAt).every((frame) => frame < 4)).toBe(true);
  });
});

describe('the feather he leaves at the end', () => {
  const LYING = 16;
  const frameOf = (feather) =>
    drawnBy((painter, sheets) =>
      KRUT_HAZARD_DRAWERS.krutKeepsake(
        painter,
        { x: 50, y: 184, direction: 1, ...feather },
        sheets,
      ),
    ).drawn[0][1];
  const range = (from, count) => Array.from({ length: count }, (_, i) => from + i);

  it('rocks through every slant on its way down, never skipping one', () => {
    const frames = range(0, 200).map((time) => frameOf({ time }));
    const steps = frames.slice(1).map((frame, i) => (frame - frames[i] + LYING) % LYING);

    expect(new Set(frames)).toEqual(new Set(range(0, LYING)));
    expect(steps.every((step) => step <= 1)).toBe(true);
  });

  it('is half a swing on when it faces left', () => {
    const [right, left] = [1, -1].map((direction) => frameOf({ time: 10, direction }));

    expect((left - right + LYING) % LYING).toBe(LYING / 2);
  });

  it.each([0, 12, 30, 47, 65, 92])(
    'landed at tick %i, settles frame by frame and lies',
    (landed) => {
      const start = frameOf({ time: landed });
      const frames = range(landed, 60).map((time) => frameOf({ time, landed, lies: true }));
      const settling = frames.filter((frame) => frame !== LYING);

      expect(frames.at(-1)).toBe(LYING);
      expect(settling[0] ?? start).toBe(start);
      expect(settling.every((frame, i) => i === 0 || Math.abs(frame - settling[i - 1]) <= 1)).toBe(
        true,
      );
    },
  );

  it('has the sun run over its tip now and then', () => {
    const frames = range(100, 160).map((time) => frameOf({ time, landed: 0, lies: true }));

    expect(new Set(frames)).toEqual(new Set([LYING, 17, 18, 19]));
    expect(frames.filter((frame) => frame > LYING)).toHaveLength(18);
  });
});

describe('the furrow of his landing', () => {
  // Bug: over the edge of a step it hung in the air, as long as its picture.
  it('is only where there is a floor for it', () => {
    const floorAt = (x) => (x < 60 ? 184 : 240);
    const { clips } = drawnBy((painter, sheets) =>
      KRUT_HAZARD_DRAWERS.krutGouge(painter, { x: 50, y: 184, time: 5, life: 80 }, sheets, {
        floorAt,
      }),
    );

    expect(clips).toHaveLength(1);
    expect(clips[0][1]).toBe(60);
  });
});
