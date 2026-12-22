import { describe, expect, it } from 'vitest';
import { drawBoatSpray, headway, slapAt } from '../../../../src/render/scene/ambient/boat-spray.js';
import { pictureRecorder, picturesOf } from '../../../support/picture-recorder.js';

const EFFECT = {
  spray: {
    bow: { frames: ['bow-0', 'bow-1'], period: 8, y: 190, alpha: 0.9, at: { spRaft: 120 } },
    drops: { frames: ['drops-0', 'drops-1'], period: 6, y: 160, at: { spRaft: [20, 110] } },
    slaps: { frames: ['slap-0'], period: 9, y: 188, half: 10, reach: 20, at: [300, 700] },
  },
};
const sprites = picturesOf({
  ...{ 'bow-0': [20, 10], 'bow-1': [20, 10], 'slap-0': [20, 10] },
  ...{ 'drops-0': [6, 20], 'drops-1': [6, 20] },
});
const raft = (x, extra) => ({
  ...{ kind: 'spRaft', x, width: 104, sailing: true, mooring: 1900 },
  ...extra,
});

function sprayOf(boats, effect = EFFECT) {
  const { painter, drawn } = pictureRecorder();
  drawBoatSpray(painter, { effect, boats, tick: 0, sprites, worldX: 1100, zoneLeft: 1000 });

  return drawn;
}

const namesOf = (drawn, kind) => drawn.filter(({ name }) => name.startsWith(kind));

describe('the water a hauled boat pushes', () => {
  it('stands in a wave at its bow and runs in drops off its rope blocks', () => {
    const drawn = sprayOf([raft(1400)]);

    // the raft's deck starts 15 columns into its picture
    expect(namesOf(drawn, 'bow')).toMatchObject([{ x: 1400 - 15 + 120 - 1100, y: 190 }]);
    expect(namesOf(drawn, 'drops').map(({ x }) => x)).toEqual([305, 395]);
  });

  it('slaps what stands in the water as an end of the hull goes by, and nothing else', () => {
    const slapped = namesOf(sprayOf([raft(1318)]), 'slap');

    expect(slapped).toHaveLength(1);
    expect(slapped[0].x).toBe(1300 - 10 - 1100);
    expect(slapAt(raft(1250), 1300, 20)).toBe(0);
  });

  it('dies down as the boat comes in to its mooring, and is still before it casts off', () => {
    const strengths = [1700, 1880, 1900].map((x) => headway(raft(x)));

    expect(strengths[0]).toBe(1);
    expect(strengths[1]).toBeGreaterThan(0);
    expect(strengths[1]).toBeLessThan(0.5);
    expect(strengths[2]).toBe(0);
    expect(sprayOf([raft(1400, { sailing: false })])).toEqual([]);
  });

  it('is not drawn on a road that gives its boats none', () => {
    expect(sprayOf([raft(1400)], {})).toEqual([]);
  });
});
