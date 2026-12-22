import { describe, expect, it } from 'vitest';
import { createPainter } from '../../../../src/render/painter.js';
import { drawTimberProps } from '../../../../src/render/scene/timber-props.js';
import { PROP_WARN } from '../../../../src/sim/hazards/timber-props.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const picture = (name) => ({
  ready: true,
  image: { width: 48, height: 79, recordingId: () => name },
});
const backdrop = {
  tiles: { dress: { log: picture('log'), 'log-b': picture('log-b'), flat: picture('flat') } },
  fallingBlocks: { prop: 'log', propFallen: 'flat' },
};
const mission = { theme: 'samborPreiKuk' };

function drawn(prop, { tickCount = 0, cameraX = 0, fallingBlocks = [] } = {}) {
  const { context, log } = createRecordingContext(null);
  const standing = { x: 200, floor: 184, size: [40, 32] };
  const game = { tickCount, fallingBlocks, timberProps: [{ ...standing, ...prop }] };
  drawTimberProps(createPainter(context), { game, backdrop, mission, cameraX });

  return log;
}

const images = (log) => log.filter((entry) => entry.startsWith('drawImage('));
const rects = (log) =>
  log
    .filter((entry) => entry.startsWith('fillRect('))
    .map((entry) => entry.slice(9, -1).split(',').map(Number));

describe('a timber prop on the road', () => {
  it('stands whole with its block, and lies flat once it has fallen', () => {
    expect(images(drawn({ state: 'standing' }))).toEqual(['drawImage(log,176,105)']);
    expect(images(drawn({ state: 'fallen' }))).toEqual(['drawImage(flat,176,105)']);
    expect(images(drawn({ state: 'standing', look: 'b' }))).toEqual(['drawImage(log-b,176,105)']);
  });

  it('leans on its foot as it gives, a pixel and then two at its top', () => {
    const topOf = (time) => {
      const bands = images(drawn({ state: 'giving', time })).map((entry) =>
        entry.slice(10, -1).split(',').slice(5, 7).map(Number),
      );

      return { top: bands[0][0] - 176, foot: bands.at(-1)[0] - 176, rows: bands.map(([, y]) => y) };
    };

    expect(topOf(2)).toEqual({ top: 1, foot: 0, rows: [105, 132, 159] });
    expect(topOf(PROP_WARN - 4)).toEqual({ top: 2, foot: 0, rows: [105, 132, 159] });
  });

  it('marks the floor its block will strike in red the whole time, and nothing while it stands', () => {
    const marks = Array.from({ length: PROP_WARN }, (_, time) =>
      rects(drawn({ state: 'giving', time }, { tickCount: time })).find(([, y]) => y === 182),
    );

    expect(marks.every((mark) => String(mark) === '180,182,40,3')).toBe(true);
    expect(rects(drawn({ state: 'standing' }))).toEqual([]);
  });

  it('keeps the mark until the block is down, for one that warns', () => {
    const fallen = (state, warns = true) =>
      rects(drawn({ state: 'fallen', warns }, { fallingBlocks: [{ x: 200, state }] })).length;

    expect(fallen('falling')).toBe(2);
    expect(fallen('landed')).toBe(0);
    expect(fallen('falling', false)).toBe(0);
  });

  it('runs dust from under its block all across it, never past the floor', () => {
    const dust = rects(drawn({ state: 'giving', time: 3 }, { tickCount: 31 })).filter(
      ([, , width]) => width === 1,
    );
    const across = dust.map(([x]) => x);

    expect(dust.length).toBeGreaterThanOrEqual(8);
    expect([Math.min(...across), Math.max(...across)]).toEqual([180, 217]);
    expect(dust.every(([, y]) => y >= 144 && y + 2 <= 184)).toBe(true);
  });

  it('is not drawn far off the screen', () => {
    expect(images(drawn({ state: 'standing' }, { cameraX: 300 }))).toEqual([]);
  });
});
