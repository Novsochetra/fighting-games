import { KING_AT } from '../../../data/enemies/pressure-king-spots.js';
import { drawTankPuffs } from '../../fx/pressure-king-strips.js';

// what he lets out of the valves of his swollen tanks, higher the harder he blows
export function drawValves(painter, sheets, { boss, at }) {
  const { steams, time, pose } = boss.duel;
  if (steams <= 0 || pose[0] !== 'pressure') {
    return;
  }

  KING_AT.valves.forEach(([ahead, up], i) => {
    const valve = { x: at.x + boss.facing * ahead, y: at.y - up, time: time + i * 17, steams };
    drawTankPuffs(painter, sheets, valve);
  });
}
