import { RENDER_SCALE } from '../../config.js';
import { AP_CHINS } from '../../data/ap-chins.js';
import { enemySpriteFrame } from '../enemy-animation.js';

// where the ribbon of her light begins: under her chin, as her head is turned in the picture of her that shows
export function chinOf(boss) {
  const [strip, index] = enemySpriteFrame(boss);
  const [ahead, down] = AP_CHINS[strip].slice(index * 2);
  const pixel = boss.scale / RENDER_SCALE;

  return { x: boss.x + boss.facing * ahead * pixel, y: boss.y + down * pixel };
}
