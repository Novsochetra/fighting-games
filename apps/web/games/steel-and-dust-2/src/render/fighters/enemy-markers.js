import { COLORS } from '../../art/colors.js';
import { HUD_COLORS } from '../../art/hud-colors.js';
import { bodyPoint } from '../../sim/fighters/body-point.js';
import { drawText } from '../text/draw-text.js';

const markScale = ({ move, def }) => move.mark?.scale ?? (def.boss ? 2 : 1);

// raiders flash a "!" during the wind-up so the player can react
export function drawWindupWarning(painter, fighter, tickCount) {
  const move = fighter.move;
  if (fighter.state !== 'attack' || move.calm) {
    return;
  }

  // a move may ask for a mark of its own size and length
  const ticks = move.mark?.ticks ?? 12;
  if (fighter.moveTime >= Math.min(ticks, move.startup)) {
    return;
  }

  const head = fighter.def.head ? bodyPoint(fighter, fighter.def.head) : fighter.joints.head;
  drawText(painter, '!', {
    x: head.x,
    y: head.y - 12 * fighter.scale,
    color: (tickCount >> 1) & 1 ? COLORS.gold : COLORS.red,
    scale: markScale(fighter),
    align: 'center',
  });
}

export function drawEnemyHealth(painter, fighter) {
  if (fighter.def.boss || fighter.hpBarTime <= 0 || fighter.state === 'ko') {
    return;
  }

  const x = Math.round(fighter.x - 10);
  const y = Math.round(fighter.y - 46);
  painter.use(COLORS.outline).rect(x - 1, y - 1, 22, 5);
  painter.use(HUD_COLORS.barTrough).rect(x, y, 20, 3);
  painter.use(HUD_COLORS.barLag).rect(x, y, Math.ceil((20 * fighter.hpLag) / fighter.maxHp), 3);
  painter.use(COLORS.red).rect(x, y, Math.ceil((20 * fighter.hp) / fighter.maxHp), 3);
  painter.use(COLORS.coral).rect(x, y, Math.ceil((20 * fighter.hp) / fighter.maxHp), 1);
}
