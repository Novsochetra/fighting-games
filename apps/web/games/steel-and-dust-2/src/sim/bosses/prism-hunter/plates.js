import { groundAt } from '../../stage/terrain.js';
import { stoneChips } from './chips.js';

const FALLS = 0.24;
const BOUNCE = 0.34;
const SETTLES = 1;
const PLATE_THROWS = [
  { ahead: 20, up: 52, vx: 0.9, vy: -2.2 },
  { ahead: -16, up: 48, vx: -1.1, vy: -2.6 },
  { ahead: 4, up: 40, vx: 0.3, vy: -3 },
];
const PLATE_HALF_HEIGHTS = [8, 9, 6];

export function dropPlate(game, boss, i) {
  const { ahead, up, vx, vy } = PLATE_THROWS[i];
  const plate = { i, x: boss.x + boss.facing * ahead, y: boss.y - up, vx: vx * boss.facing, vy };
  boss.duel.plates.push(plate);
  stoneChips(game, { x: plate.x, y: plate.y, count: 6, spread: 6, up: 1.6 });
  game.io.sfx('hunterPlate', false, { x: plate.x });
}

export function movePlates(game, { duel }) {
  for (const plate of duel.plates) {
    const floor = groundAt(game.terrain, plate.x) - PLATE_HALF_HEIGHTS[plate.i];
    plate.vy += FALLS;
    plate.x += plate.vx;
    plate.y = Math.min(floor, plate.y + plate.vy);
    if (plate.y === floor && plate.vy > 0) {
      plate.vy = plate.vy > SETTLES ? -plate.vy * BOUNCE : 0;
      plate.vx *= 0.5;
    }
  }
}
