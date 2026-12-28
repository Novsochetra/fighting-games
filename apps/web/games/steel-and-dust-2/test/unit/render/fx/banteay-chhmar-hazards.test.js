import { describe, expect, it } from 'vitest';
import { FX_SPRITES } from '../../../../src/data/fx-sprites.js';
import { drawGroundHazards, drawProjectiles } from '../../../../src/render/fx/hazards.js';
import { STONE_FLIES } from '../../../../src/sim/hazards/dusk-stones.js';
import { WAVE_RISES } from '../../../../src/sim/hazards/hive-titan-waves.js';
import { drawnRects, recordingPainter } from './fx-recorder.js';

const FLOOR = 184;
const NAMES = ['bcSack', 'hiveTitanWave', 'hiveTitanOrb'];
const sheets = {
  images: Object.fromEntries(
    NAMES.map((name) => [name, { recordingId: () => name, width: FX_SPRITES[name].frameWidth }]),
  ),
  ready: Object.fromEntries(NAMES.map((name) => [name, true])),
  tints: null,
};
const shot = (kind, more = {}) => ({ kind, x: 200, y: 120, direction: 1, time: 0, ...more });
const stone = (time) => shot('duskStone', { time, vy: 1, speed: 2, to: 260, floor: FLOOR });

function picturesOf(projectile) {
  const { painter, log } = recordingPainter();
  drawProjectiles(painter, [projectile], sheets);

  return log.filter((call) => call.startsWith('drawImage(')).map((call) => call.split(/[(,]/)[1]);
}

function marksOf(projectile) {
  const { painter, log } = recordingPainter();
  drawGroundHazards(painter, [projectile], sheets);

  return drawnRects(log);
}

describe('what is thrown on the road to Banteay Chhmar', () => {
  it("is each its own picture: the quarry's sack, the Hive Titan's wave of dust and his stone", () => {
    const wave = shot('dustWave', { time: WAVE_RISES, sinksAt: 200 });

    expect(picturesOf(shot('stoneSack'))).toEqual(['bcSack']);
    expect(picturesOf(wave)).toEqual(['hiveTitanWave']);
    expect(picturesOf(stone(10))).toEqual(['hiveTitanOrb']);
  });

  it('marks where a stone of his will fall until it has', () => {
    const marks = marksOf(stone(10));

    expect(marks.length).toBeGreaterThan(0);
    expect(marks.every(({ x, width }) => x < 260 && x + width > 260)).toBe(true);
    expect(marksOf(stone(STONE_FLIES))).toEqual([]);
  });
});
