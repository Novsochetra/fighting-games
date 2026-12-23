import { BOSS_ULT_COLORS } from '../../art/boss-colors.js';
import { VIEW_WIDTH } from '../../config.js';
import { AP_CAPTION } from '../../data/ap.js';
import { clamp } from '../../lib/math.js';
import { addFloatText } from '../fx/effects.js';

const widthOf = (text) => text.length * AP_CAPTION.letter;

// over her crown, or, where the hearts and the coins would hide it, beside her head toward the middle of the picture
export function captionAt(camera, { x, y }, text) {
  const { up, aside, side, top } = AP_CAPTION;
  const half = widthOf(text) / 2;
  const isHigh = y - up < top;
  const toMiddle = x < camera.x + VIEW_WIDTH / 2 ? 1 : -1;
  const middle = isHigh ? x + toMiddle * (aside + half) : x;

  return {
    x: clamp(middle, camera.x + side + half, camera.x + VIEW_WIDTH - side - half),
    y: Math.max(top, isHigh ? y : y - up),
  };
}

export function callOut(game, boss, { name }) {
  const color = BOSS_ULT_COLORS[boss.kind].title;
  addFloatText(game, { ...captionAt(game.camera, boss, name), text: name, color });
  game.io.sfx('apLights', false, { x: boss.x });
}
