import { describe, expect, it } from 'vitest';
import { COLORS } from '../../../../src/art/colors.js';
import { ENEMY_MOVES } from '../../../../src/data/enemies/enemy-moves.js';
import { ENEMY_TYPES } from '../../../../src/data/enemies/enemy-types.js';
import { drawDangerZone } from '../../../../src/render/fighters/danger-zone.js';
import { drawnRects, recordingPainter } from '../fx/fx-recorder.js';

const ROAD = 184;
const def = ENEMY_TYPES.yeak;
const sweep = ENEMY_MOVES.clubSweep;
const [ahead, , width] = sweep.hitbox;
const REACH = (ahead + width) * def.scale;

// the red lane's two ends, from the feet of the one who swings
function laneOf(fields) {
  const { painter, log } = recordingPainter();
  const swinger = { x: 200, y: ROAD, facing: 1, def, scale: def.scale, move: sweep, moveTime: 0 };
  drawDangerZone(painter, { ...swinger, ...fields }, 0, ROAD);
  const [lane] = drawnRects(log).filter(({ color }) => color === COLORS.red);

  return [lane.x - 200, lane.x + lane.width - 200];
}

describe('the lane of a blow a stone can take', () => {
  it('stops at the stone, whichever way he swings', () => {
    expect(laneOf({ laneEnd: 40 })).toEqual([0, 40]);
    expect(laneOf({ laneEnd: 40, facing: -1 })).toEqual([-40, 0]);
  });

  it('is as long as the blow where no stone stands within it', () => {
    expect(laneOf({})).toEqual([0, REACH]);
    expect(laneOf({ laneEnd: REACH + 60 })).toEqual([0, REACH]);
  });

  it('runs on past the stone when the move goes over it', () => {
    expect(laneOf({ laneEnd: 40, move: { ...sweep, sheltered: false } })).toEqual([0, REACH]);
  });
});
