import { FX_COLORS } from '../../art/fx-colors.js';
import { shake } from '../fx/camera-fx.js';
import { addRing } from '../fx/effects.js';
import { addSparks } from '../fx/particles.js';

export function flashStone(game, { x, y }) {
  addRing(game, { x, y, color: FX_COLORS.gazeGold, big: true });
  addSparks(game, { x, y, count: 26, color: FX_COLORS.gazeGold, speed: 3 });
  shake(game, 2, 14);
  game.io.sfx('heavy', false, { x });
}
