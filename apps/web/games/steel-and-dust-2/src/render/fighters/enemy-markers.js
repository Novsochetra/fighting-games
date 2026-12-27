import { COLORS } from '../../art/colors.js';
import { HUD_COLORS } from '../../art/hud-colors.js';
import { bodyPoint } from '../../sim/fighters/body-point.js';
import { drawText } from '../text/draw-text.js';

const markScale = ({ move, def }) => move.mark?.scale ?? (def.boss ? 2 : 1);

// a move may ask for a mark of its own size and length (`mark`)
const warnsFor = ({ mark, startup }) => Math.min(mark?.ticks ?? 12, startup);

// where the "!" of a wind-up begins, over his head; null while he threatens nobody
export function warningAt(fighter) {
  const { move, def } = fighter;
  if (fighter.state !== 'attack' || move.calm || fighter.moveTime >= warnsFor(move)) {
    return null;
  }

  const head = def.head ? bodyPoint(fighter, def.head) : fighter.joints.head;

  return { x: head.x, y: head.y - 12 * fighter.scale };
}

// raiders flash a "!" during the wind-up so the player can react
export function drawWindupWarning(painter, fighter, tickCount) {
  const at = warningAt(fighter);
  if (at) {
    drawText(painter, '!', {
      ...at,
      color: (tickCount >> 1) & 1 ? COLORS.gold : COLORS.red,
      scale: markScale(fighter),
      align: 'center',
    });
  }
}

export const showsHealth = (fighter) =>
  fighter.side !== 'player' && !fighter.def.boss && fighter.hpBarTime > 0 && fighter.state !== 'ko';

export function drawHealthBar(painter, { hp, hpLag, maxHp }, { left, top }) {
  const [x, y] = [left + 1, top + 1];
  painter.use(COLORS.outline).rect(left, top, 22, 5);
  painter.use(HUD_COLORS.barTrough).rect(x, y, 20, 3);
  painter.use(HUD_COLORS.barLag).rect(x, y, Math.ceil((20 * hpLag) / maxHp), 3);
  painter.use(COLORS.red).rect(x, y, Math.ceil((20 * hp) / maxHp), 3);
  painter.use(COLORS.coral).rect(x, y, Math.ceil((20 * hp) / maxHp), 1);
}

function drawEnemyHealth(painter, fighter) {
  if (showsHealth(fighter)) {
    const left = Math.round(fighter.x - 10) - 1;
    drawHealthBar(painter, fighter, { left, top: Math.round(fighter.y - 46) - 1 });
  }
}

// on a road whose words lie on the screen itself these do too (play-words.js)
export function drawMarks(painter, fighter, tickCount) {
  drawWindupWarning(painter, fighter, tickCount);
  drawEnemyHealth(painter, fighter);
}
