import { VIEW_WIDTH } from '../../config.js';
import { LAKE_SPRITES } from '../../data/lake-sprites.js';
import { drawLakeFrame, lakeSpriteOnScreen } from './lake-sprites.js';
import { drawLights } from './scene-lights.js';

function drawLandingLights(context, { landing, halo, tick }) {
  const { lights, anchorX, anchorY } = LAKE_SPRITES[landing.kind];
  const x = Math.round(landing.x) - anchorX;
  const top = Math.round(landing.y) - anchorY;
  const placed = (lights ?? []).map(([lightX, lightY]) => [lightX, top + lightY]);

  drawLights(context, { halo, lights: placed, x, tick });
}

// the painted torches are still
function drawLandingFlames(context, { landing, sheets, tick }) {
  const { flames, anchorX, anchorY } = LAKE_SPRITES[landing.kind];
  const x = Math.round(landing.x) - anchorX;
  const top = Math.round(landing.y) - anchorY;

  (flames ?? []).forEach(([flameX, flameY], index) => {
    const frame = ((tick >> 2) + index) % LAKE_SPRITES.torch.frames;
    // the painted frames barely differ: turning the flame now and then makes it lick
    const facing = Math.floor((tick + index * 5) / 9) % 2 ? -1 : 1;
    drawLakeFrame(context, sheets, {
      name: 'torch',
      frame,
      x: x + flameX,
      y: top + flameY,
      facing,
    });
  });
}

export function drawLandings(painter, { landings, cameraX, sheets, tick, halo }) {
  for (const landing of landings ?? []) {
    if (lakeSpriteOnScreen(landing.kind, landing.x, cameraX, VIEW_WIDTH)) {
      drawLakeFrame(painter.context, sheets, { name: landing.kind, x: landing.x, y: landing.y });
      drawLandingFlames(painter.context, { landing, sheets, tick });
      drawLandingLights(painter.context, { landing, halo, tick });
    }
  }
}
