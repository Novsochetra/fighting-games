import { describe, expect, it } from 'vitest';
import { drawFalseNagaChest } from '../../../../src/render/fx/false-naga-chest.js';
import { CHEST_TICKS, chestHeight } from '../../../../src/sim/bosses/false-naga-chest.js';
import { recordingPainter } from './fx-recorder.js';

const NAMES = ['falseNagaColumn', 'chest'];
const every = (value) => Object.fromEntries(NAMES.map((name) => [name, value(name)]));
const SHEETS = {
  images: every((name) => ({ recordingId: () => name })),
  ready: every(() => true),
  tints: new Map(),
};
const ROW = 136;

function seenAt(time) {
  const { painter, log } = recordingPainter();
  const sheets = { fxSheets: SHEETS, lootSheets: SHEETS };
  drawFalseNagaChest(painter, { x: 98, y: ROW, time }, sheets);
  const pictures = log.filter((entry) => entry.startsWith('drawImage('));

  return NAMES.map((name) => pictures.filter((entry) => entry.includes(name)).length);
}

describe('the chest the freed water brings', () => {
  it('comes up from under the paving, stands over it, and is let go of', () => {
    const ways = Array.from({ length: CHEST_TICKS }, (_, time) => chestHeight(time));
    const carried = ways.filter((height) => height !== null);

    expect(carried[0]).toBeLessThan(-20);
    expect(carried.at(-1)).toBeGreaterThan(8);
    expect(carried).toEqual([...carried].sort((one, other) => one - other));
    expect(ways.at(-1)).toBeNull();
  });

  it('stands on two columns of water', () => {
    expect(seenAt(20)).toEqual([2, 1]);
  });

  it('leaves only the water falling back once it is on the stones, then nothing', () => {
    expect(seenAt(44)).toEqual([1, 0]);
    expect(seenAt(CHEST_TICKS)).toEqual([0, 0]);
  });
});
