import { describe, expect, it } from 'vitest';
import { createPainter } from '../../../../src/render/painter.js';
import { birdAt } from '../../../../src/render/ride/floor-birds.js';
import { stoneAt } from '../../../../src/render/ride/floor-stones.js';
import {
  drawFramedFloor,
  drawLipUnder,
  frameAt,
  sagUnder,
} from '../../../../src/render/ride/framed-floor.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const picture = (name, width = 98) => ({
  ready: true,
  image: { width, height: 60, recordingId: () => name },
});

const floor = {
  frames: ['whole', 'cracked', 'sagging'].map((name) => picture(name)),
  ends: picture('ends'),
  lip: { picture: picture('lip'), drop: 86 },
  sags: [0, 1, 4],
  ...{ rise: 20, under: 36, joints: [40] },
  burst: { picture: picture('dust', 528), width: 176, rise: 50, period: 3 },
};
const spot = { x: 100, width: 80, floor: 104 };

function drawn(ride) {
  const { context, log } = createRecordingContext(null);
  drawFramedFloor(createPainter(context), { spot, floor, ride, tick: 9, colors: { dust: '#cba' } });

  return log.filter((call) => call.startsWith('drawImage(')).map((call) => call.slice(10, -1));
}

describe('a floor that breaks in pictures of its own', () => {
  it('lies whole until the heroes stand on it, over the broken floor under it', () => {
    expect(drawn(null)).toEqual(['lip,91,190', 'whole,91,84']);
  });

  it('cracks as they stand on it and sinks under them, and they with it', () => {
    const at = (time) => frameAt({ time, brace: 48 }, 3);

    expect([0, 23, 24, 47].map(at)).toEqual([1, 1, 2, 2]);
    expect([0, 24, 48].map((time) => sagUnder({ breaks: floor }, { time, brace: 48 }))).toEqual([
      1, 4, 0,
    ]);
    expect(sagUnder({}, { time: 24, brace: 48 })).toBe(0);
  });

  it('is gone but for its ends the tick it breaks, in a cloud that soon thins to nothing', () => {
    expect(drawn({ time: 48, brace: 48 }).slice(1)).toEqual([
      'ends,91,84',
      'dust,0,0,176,60,52,54,176,60',
    ]);
    expect(drawn({ time: 57, brace: 48 }).slice(1)).toEqual(['ends,91,84']);
  });

  it('shows the broken floor below the edge of the zone he leaves', () => {
    const { context, log } = createRecordingContext(null);
    const ride = { from: { screenX: 300, floor: 104 }, carrier: { width: 80 } };
    drawLipUnder(createPainter(context), { floor, ride, zoneTop: -40 });

    expect(log).toContain('rect(0,176,384,216)');
    expect(log).toContain('drawImage(lip,291,150)');
  });
});

describe('the stones of a floor', () => {
  const ride = {
    ...{ kind: 'fall', brace: 48, length: 150, midFloor: 120 },
    from: { screenX: 300, floor: 104 },
    to: { screenX: 28, floor: 120 },
  };
  const layout = { travel: 900, scroll: 0 };
  const stone = { at: [40, 11], over: 60, ahead: 50, follow: 1 };

  it('start where they lay in it and come down before the heroes', () => {
    const first = stoneAt(stone, { ride: { ...ride, time: 48 }, layout });
    const last = stoneAt(stone, { ride: { ...ride, time: 150 }, layout });

    expect(first).toEqual({ x: 340, y: 115, rising: 900 });
    expect(last).toMatchObject({ x: 68, y: 181 });
  });
});

describe('the birds by a floor', () => {
  it('sit there until it cracks, then are off one after another', () => {
    const at = (time, index) => birdAt([60, -14], { ride: { time }, index, frames: 4 });

    expect(birdAt([60, -14], { ride: null, index: 0, frames: 4 })).toEqual({
      frame: 0,
      x: 60,
      y: -14,
    });
    expect(at(4, 0)).toMatchObject({ frame: 2, x: 67, y: -16 });
    expect(at(4, 1)).toMatchObject({ frame: 0, y: -14 });
  });

  it('do not sit as one stamp: each goes through a round of its own', () => {
    const sits = [
      [0, 4],
      [5, 5, 0],
    ];
    const seen = (index) =>
      [0, 30, 60].map((tick) => birdAt([0, 0], { ride: null, index, frames: 4, tick, sits }).frame);

    expect(seen(0)).toEqual([0, 4, 0]);
    expect(seen(1)).toEqual([5, 5, 0]);
  });
});
