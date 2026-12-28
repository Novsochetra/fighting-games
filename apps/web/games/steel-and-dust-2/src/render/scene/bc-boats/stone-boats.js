import { drawPanel } from './panel.js';
import { drawSoldierBoat } from './soldier-boat.js';
import { drawWarBoat } from './war-boat.js';

// the boats cut from stone are drawn their own way (`drawn` in data/boats-banteay-chhmar.js)
export const STONE_BOATS = { war: drawWarBoat, soldier: drawSoldierBoat };

// the war boat's panel stands behind every hull, hers and the raiders'
export function drawGatePanel(painter, { boats, sheets, tick, cameraX }) {
  const boat = (boats ?? []).find((one) => one.stage);
  if (boat) {
    drawPanel(painter, { boat, parts: sheets.parts, tick, cameraX });
  }
}
