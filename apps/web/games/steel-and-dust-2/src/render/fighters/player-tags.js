import { HERO_THEMES } from '../../art/hero-themes.js';
import { heroById } from '../../data/heroes.js';
import { heroIdOf } from '../../sim/coop/heroes.js';
import { drawText } from '../text/draw-text.js';

// over a hero's head, in their own pixels
const TAG_HEIGHT = 54;

// in a run for two each hero carries P1 or P2 over their head in their Shade's spark, so two
// players tell their heroes apart at a glance, even playing the same Shade
export function drawPlayerTags(painter, game) {
  if (!game.partner || game.mode === 'title') {
    return;
  }

  const tags = [
    ['P1', game.player],
    ['P2', game.partner],
  ];
  for (const [text, hero] of tags) {
    if (!hero.away) {
      const color = HERO_THEMES[heroById(heroIdOf(game, hero)).id].spark;
      drawText(painter, text, { x: hero.x, y: hero.y - TAG_HEIGHT, color, align: 'center' });
    }
  }
}
