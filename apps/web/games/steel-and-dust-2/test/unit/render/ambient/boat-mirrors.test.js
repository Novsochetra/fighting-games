import { describe, expect, it } from 'vitest';
import { drawBoatMirrors } from '../../../../src/render/scene/ambient/boat-mirrors.js';
import { pictureRecorder, picturesOf } from '../../../support/picture-recorder.js';

const EFFECT = {
  y: 201,
  alpha: 0.8,
  period: 10,
  mirrors: { spRaft: ['log-0', 'log-1'] },
  wake: { frames: ['wake-0', 'wake-1'], period: 10, y: 196, under: 12, alpha: 0.9 },
};
const sprites = picturesOf({ 'log-0': [136, 16], 'log-1': [136, 16], 'wake-0': [120, 18] });
const raft = (x, extra) => ({
  kind: 'spRaft',
  x,
  width: 104,
  sailing: true,
  mooring: 1900,
  ...extra,
});

// a lake from 1088 to 1952, in a zone whose left wall is at 1000
function drawnFor(boats, { tick = 0, cameraX = 100 } = {}) {
  const { painter, drawn } = pictureRecorder();
  const clips = [];
  const clip = { beginPath: () => {}, rect: (...box) => clips.push(box), clip: () => {} };
  Object.assign(painter.context, clip);
  const game = { boats, terrain: { water: [{ lake: true, from: 1088, to: 1952 }] } };
  drawBoatMirrors(painter, { effect: EFFECT, tick, cameraX, zoneLeft: 1000, sprites, game });

  return { drawn, clips };
}

describe('what the water gives back of a hauled boat', () => {
  it('lies straight under the boat, laid on as it is, and plays through its frames', () => {
    const { drawn } = drawnFor([raft(1200, { sailing: false })]);
    const later = drawnFor([raft(1200, { sailing: false })], { tick: 10 }).drawn;

    // the raft's deck starts 15 columns into its picture
    expect(drawn).toMatchObject([
      { name: 'log-0', x: 1200 - 15 - 1100, y: 201, alpha: 0.8, blend: 'source-over' },
    ]);
    expect(later[0].name).toBe('log-1');
  });

  it('trails one wake, from the stern of the last boat, once it is under way', () => {
    const { drawn } = drawnFor([raft(1400), raft(1240)]);
    const wakes = drawn.filter(({ name }) => name === 'wake-0');

    expect(wakes).toHaveLength(1);
    expect(wakes[0].x + wakes[0].width).toBe(1240 - 15 + 12 - 1100);
  });

  it('keeps to the open water, off the landings', () => {
    const [[x, , width]] = drawnFor([raft(1200)], { cameraX: 0 }).clips;

    expect(x).toBeGreaterThan(88);
    expect(x + width).toBeLessThanOrEqual(384);
  });

  it("is not drawn for the raiders' boats, nor on a road without a lake", () => {
    expect(drawnFor([raft(1200, { raiders: true })]).drawn).toEqual([]);

    const { painter, drawn } = pictureRecorder();
    drawBoatMirrors(painter, { effect: EFFECT, tick: 0, cameraX: 0, sprites, game: null });
    expect(drawn).toEqual([]);
  });
});
