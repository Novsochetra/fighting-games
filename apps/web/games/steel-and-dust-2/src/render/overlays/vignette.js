import { HUD_COLORS } from '../../art/hud-colors.js';
import { VIEW_HEIGHT, VIEW_WIDTH } from '../../config.js';
import { lowHealthWash, WASH } from '../../sim/combat/hurt-wash.js';

// how far from the middle of the picture the red begins, by the wash it is
const CLEAR = {
  [WASH.edge]: VIEW_HEIGHT * 0.78,
  [WASH.half]: VIEW_HEIGHT * 0.55,
  [WASH.full]: VIEW_HEIGHT * 0.35,
};

function lowHealth({ player, tickCount }) {
  return player.hp > 0 && player.hp / player.maxHp <= 0.3
    ? 0.35 + 0.25 * Math.sin(tickCount * 0.12)
    : 0;
}

// the stronger of the two, or the wider where they are as strong
function washNow(game) {
  const low = { alpha: lowHealth(game), wash: lowHealthWash(game) };
  const struck = {
    alpha: (game.hurtFlash / 14) * (game.settings.flash ? 0.8 : 0.4),
    wash: game.hurtWash ?? WASH.full,
  };

  return struck.alpha > low.alpha ? struck : low;
}

function gradient(context, view, wash) {
  if (!view.vignettes[wash]) {
    const center = [VIEW_WIDTH / 2, VIEW_HEIGHT / 2];
    const red = context.createRadialGradient(...center, CLEAR[wash], ...center, VIEW_WIDTH * 0.62);
    red.addColorStop(0, HUD_COLORS.vignetteClear);
    red.addColorStop(1, HUD_COLORS.vignetteRed);
    view.vignettes[wash] = red;
  }

  return view.vignettes[wash];
}

// red edges when hurt or low on health
export function drawVignette(painter, game, view) {
  if (!game.player || game.mode === 'title') {
    return;
  }

  const { alpha, wash } = washNow(game);
  if (alpha <= 0.01) {
    return;
  }

  const context = painter.context;
  const fill = gradient(context, view, wash);
  context.globalAlpha = Math.min(1, alpha);
  context.fillStyle = fill;
  context.fillRect(0, 0, VIEW_WIDTH, VIEW_HEIGHT);
  context.globalAlpha = 1;
}
