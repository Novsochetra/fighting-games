import { HERO_THEMES } from '../../art/hero-themes.js';
import { heroById } from '../../data/heroes.js';
import { drawText } from '../text/draw-text.js';
import { drawBar } from './bar.js';
import { drawPlaque } from './hud-frames.js';
import { healthColor } from './health-color.js';
import { LOWER_BOX, VITALS_BOX } from './top-bar.js';

// the partner's health hangs under the player's, in a small box of its own
const PARTNER_BOX = { x: VITALS_BOX.x, ...LOWER_BOX, width: VITALS_BOX.width };
const LABEL_WIDTH = 16;
const INSET = 5;

export function drawPartnerPanel(painter, game, view) {
  const { partner } = game;
  if (!partner) {
    return;
  }

  drawPlaque(painter, view.hudFrames, 'panel', PARTNER_BOX);

  const color = HERO_THEMES[heroById(partner.heroId).id].spark;
  drawText(painter, 'P2', { x: PARTNER_BOX.x + INSET, y: PARTNER_BOX.y + 5, color });

  const fraction = partner.out ? 0 : partner.hp / partner.maxHp;
  drawBar(painter, {
    x: PARTNER_BOX.x + INSET + LABEL_WIDTH,
    y: PARTNER_BOX.y + 5,
    width: PARTNER_BOX.width - INSET * 2 - LABEL_WIDTH,
    height: 6,
    fraction,
    lag: partner.hpLag / partner.maxHp,
    color: healthColor(fraction, game.tickCount),
  });
}
