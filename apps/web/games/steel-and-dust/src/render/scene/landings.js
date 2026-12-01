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

export function drawLandings(painter, { landings, cameraX, sheets, tick, halo }) {
  for (const landing of landings ?? []) {
    if (lakeSpriteOnScreen(landing.kind, landing.x, cameraX, VIEW_WIDTH)) {
      drawLakeFrame(painter.context, sheets, { name: landing.kind, x: landing.x, y: landing.y });
      drawLandingLights(painter.context, { landing, halo, tick });
    }
  }
}
