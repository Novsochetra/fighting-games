import { drawBanner, drawGoArrow, drawOffscreenArrows } from './alerts.js';
import { barFrame, drawBossBar } from './boss-bar.js';
import { drawBossCall } from './boss-call.js';
import { drawClock } from './clock.js';
import { drawCombo } from './combo.js';
import { drawFrameData } from './frame-data.js';
import { drawMissionSummary } from './mission-summary.js';
import { drawPlayerPanel } from './player-panel.js';
import { drawPurse } from './purse.js';
import { drawScore } from './score.js';

export function drawHud(painter, game, view) {
  drawPlayerPanel(painter, game, view);
  drawClock(painter, game, view);
  drawScore(painter, game, view);
  drawPurse(painter, game, view);
  drawCombo(painter, game);
  drawBossBar(painter, game.boss, barFrame(game, view));
  drawGoArrow(painter, game);
  drawOffscreenArrows(painter, game);
  drawBossCall(painter, game);
  drawBanner(painter, game);
  drawMissionSummary(painter, game, view);
  if (game.settings.hitboxes) {
    drawFrameData(painter, game);
  }
}
