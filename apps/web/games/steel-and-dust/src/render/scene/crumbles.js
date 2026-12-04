import { VIEW_WIDTH } from '../../config.js';
import { rideColors } from '../ride/ride-colors.js';

// a ledge about to give way: cracks run across its top, wider as it goes, and dust falls from
// its underside
export function drawCrumbles(painter, { game, mission, cameraX }) {
  const colors = rideColors(mission.theme);
  for (const crumble of game.crumbles ?? []) {
    const { x, y, width } = crumble.platform;
    if (crumble.state !== 'warning' || x > cameraX + VIEW_WIDTH || x + width < cameraX) {
      continue;
    }

    const share = crumble.time / crumble.warn;
    painter.use(colors.crack);
    for (let joint = x + 7; joint < x + width - 4; joint += 13) {
      painter.rect(joint, y, 1, 2 + Math.round(share * 6));
      painter.rect(joint + 1, y + 2, Math.round(share * 4), 1);
    }

    painter.use(colors.dust);
    for (let i = 0; i < 6; i++) {
      const fall = (game.tickCount * 2 + i * 17) % 30;
      painter.alpha(1 - fall / 30).rect(x + 6 + ((i * 29) % (width - 8)), y + 16 + fall, 1, 2);
    }

    painter.alpha(1);
  }
}
