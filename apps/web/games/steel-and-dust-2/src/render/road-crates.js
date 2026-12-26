import { drawCrates } from './scene/crate.js';
import { scenePalette } from './scene/scene-palette.js';

// `art`: a road may have a painted crate among the pieces that dress it (`paintedCrate`)
export function drawRoadCrates(painter, { game, view, mission, backdrop, cameraX }) {
  drawCrates(painter, game.crates, {
    cameraX,
    look: scenePalette(mission.theme).crate,
    game,
    sheets: view.lakeSheets,
    art: backdrop?.tiles?.dress?.[mission.paintedCrate],
  });
}
