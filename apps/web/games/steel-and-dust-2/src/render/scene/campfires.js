import { VIEW_WIDTH } from '../../config.js';
import { FX_SPRITES } from '../../data/fx-sprites.js';
import { drawFxFrame } from '../fx/fx-sheets.js';

const MARGIN = 24;
const { frames, ticks } = FX_SPRITES.campfire;
// the fire is drawn a little down into the road's grass, so its round ring of stones sits in it
// rather than on its top edge
const SET_IN = 5;

// each fire flickers on its own beat, so two in view never burn in step
export function campfireFrame(fire, tick) {
  return Math.floor((tick + fire.x) / ticks) % frames;
}

// a fire of burning oil (`unseen`) is painted by the road's own dressing, not drawn here
export function drawCampfires(painter, sheets, { campfires, cameraX, tick }) {
  for (const fire of campfires) {
    if (!fire.unseen && fire.x > cameraX - MARGIN && fire.x < cameraX + VIEW_WIDTH + MARGIN) {
      const frame = campfireFrame(fire, tick);

      drawFxFrame(painter, sheets, { name: 'campfire', frame, x: fire.x, y: fire.y + SET_IN });
    }
  }
}
