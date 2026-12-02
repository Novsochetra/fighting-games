import { VIEW_WIDTH } from '../../config.js';

// on a night road the fighters are dark shapes on dark decks: a faint lamp glow behind each one,
// added onto the scene, keeps them readable without outlining them
const ALPHA = 0.16;
const WIDTH = 56;
const HEIGHT = 60;

export function drawFighterLight(painter, { game, backdrop, cameraX }) {
  const halo = backdrop?.fighterLight ? backdrop.zoneScenes?.halo : null;
  if (!halo?.ready) {
    return;
  }

  const context = painter.context;
  context.save();
  context.globalCompositeOperation = 'lighter';
  context.globalAlpha = ALPHA;
  for (const fighter of game.fighters) {
    const onScreen = fighter.x > cameraX - WIDTH && fighter.x < cameraX + VIEW_WIDTH + WIDTH;
    if (onScreen && !fighter.removed) {
      const x = Math.round(fighter.x - WIDTH / 2);
      const y = Math.round(fighter.y - HEIGHT + 6);
      context.drawImage(halo.image, x, y, WIDTH, HEIGHT);
    }
  }

  context.restore();
}
