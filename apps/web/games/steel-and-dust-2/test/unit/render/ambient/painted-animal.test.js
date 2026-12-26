import { describe, expect, it } from 'vitest';
import { drawBats } from '../../../../src/render/scene/ambient/bats.js';
import { drawBirds } from '../../../../src/render/scene/ambient/birds.js';
import { drawButterflies } from '../../../../src/render/scene/ambient/butterflies.js';
import { drawPaintedAnimal } from '../../../../src/render/scene/ambient/painted-animal.js';
import { drawVultures } from '../../../../src/render/scene/ambient/vultures.js';
import { pictureRecorder, picturesOf } from '../../../support/picture-recorder.js';
import { ALL_COLORS, SAMPLE_EFFECTS, ticksUpTo } from './ambient-recorder.js';

const sprites = picturesOf({
  up: [8, 9],
  level: [8, 9],
  down: [8, 9],
  'pale-open': [8, 8],
  'pale-shut': [3, 8],
});
const BEATS = ['up', 'level', 'down', 'level'];

function drawnBy(draw, effect, { tick, pictures = sprites }) {
  const recorder = pictureRecorder();
  const air = { effect, tick, cameraX: 0, colors: ALL_COLORS, sprites: pictures };
  draw(recorder.painter, air);

  return recorder;
}

const namesOver = (draw, effect, ticks) =>
  new Set(ticks.flatMap((tick) => drawnBy(draw, effect, { tick }).drawn.map(({ name }) => name)));

describe('an animal cut from a painting', () => {
  it('lies with its middle on its place, as it was painted, turned to fly left', () => {
    const recorder = pictureRecorder();
    drawPaintedAnimal(recorder.painter, sprites, 'up', { x: 100.4, y: 50, flip: true });

    expect(recorder.drawn).toHaveLength(1);
    expect(recorder.drawn[0]).toMatchObject({ x: 96, y: 46, blend: 'source-over', alpha: 1 });
    expect(recorder.drawn[0].isFlipped).toBe(true);
  });

  it('is left out while its picture is missing', () => {
    const recorder = pictureRecorder();
    drawPaintedAnimal(recorder.painter, {}, 'up', { x: 100, y: 50 });
    drawPaintedAnimal(recorder.painter, null, 'up', { x: 100, y: 50 });

    expect(recorder.drawn).toEqual([]);
  });
});

describe('the air with painted animals', () => {
  const flyers = [
    ['birds', drawBirds, BEATS],
    ['bats', drawBats, BEATS],
    ['vultures', drawVultures, ['up', 'level', 'down']],
    ['butterflies', drawButterflies, [BEATS, ['pale-open', 'pale-shut']]],
  ];

  it.each(flyers)('draws no shape of its own for its %s', (kind, draw, frames) => {
    const effect = { ...SAMPLE_EFFECTS[kind], frames };

    for (const tick of ticksUpTo(600, 25)) {
      expect(drawnBy(draw, effect, { tick }).rects).toEqual([]);
    }

    expect(namesOver(draw, effect, ticksUpTo(1200, 3))).toEqual(new Set(frames.flat()));
  });

  it('turns its flock to the left, the way it flies', () => {
    const { drawn } = drawnBy(drawBirds, { ...SAMPLE_EFFECTS.birds, frames: BEATS }, { tick: 300 });

    expect(drawn.length).toBeGreaterThanOrEqual(3);
    expect(drawn.every(({ isFlipped }) => isFlipped)).toBe(true);
  });

  it('turns its bats the way they cross', () => {
    const bats = { ...SAMPLE_EFFECTS.bats, frames: BEATS };
    const meanX = ({ drawn }) => drawn.reduce((sum, { x }) => sum + x, 0) / drawn.length;

    for (let crossing = 0; crossing < 10; crossing++) {
      const early = drawnBy(drawBats, bats, { tick: crossing * bats.period + 200 });
      const late = drawnBy(drawBats, bats, { tick: crossing * bats.period + 450 });
      const isLeftward = meanX(late) < meanX(early);

      expect(early.drawn.every(({ isFlipped }) => Boolean(isFlipped) === isLeftward)).toBe(true);
    }
  });

  it('turns a circling bird the way it goes round', () => {
    const lone = { ...SAMPLE_EFFECTS.vultures, count: 1, drift: 0, frames: ['up', 'up', 'up'] };
    const path = ticksUpTo(570, 10).map((tick) => drawnBy(drawVultures, lone, { tick }).drawn[0]);
    const steps = path.slice(1).map((spot, i) => ({ spot, moved: spot.x - path[i].x }));
    const sure = steps.filter(({ moved }) => Math.abs(moved) > 1);

    expect(sure.length).toBeGreaterThan(20);
    for (const { spot, moved } of sure) {
      expect(Boolean(spot.isFlipped)).toBe(moved < 0);
    }
  });
});
