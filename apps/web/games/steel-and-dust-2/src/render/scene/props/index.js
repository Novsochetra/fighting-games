import { VIEW_WIDTH } from '../../../config.js';
import { PROP_SPRITES } from '../../../data/prop-sprites.js';
import { drawGate } from './bc-gate.js';
import { drawPropSprite } from './prop-sprites.js';

// a piece is drawn while its spot is within `reach` of the screen: most are narrower than that,
// and a long one (a fallen trunk) says how far it reaches
const REACH = 90;

export function drawProps(painter, { game, cameraX, props, sheets }) {
  for (const prop of props) {
    const reach = PROP_SPRITES[prop.kind]?.reach ?? REACH;
    if (prop.x > cameraX - reach && prop.x < cameraX + VIEW_WIDTH + reach) {
      drawPropSprite(painter, sheets, prop);
    }
  }

  drawGate(painter, { game, sheets, props });
}
