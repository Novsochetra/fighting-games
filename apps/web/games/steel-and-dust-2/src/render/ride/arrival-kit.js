import { RENDER_SCALE, VIEW_HEIGHT, VIEW_WIDTH } from '../../config.js';
import { waterAt } from '../../data/missions/moats.js';
import { TILE } from '../tiles/tile-cells.js';
import { drawOpenSky } from './open-sky.js';

const FAR = VIEW_HEIGHT * 4;

// a ride whose art asks (`kitCourses`) carries its painted shaft up to that many courses under the
// arriving zone's walk line, and the zone's own ground takes over only above that line
export function kitLine({ ride, art, offsetY }) {
  return art?.kitCourses ? offsetY + ride.to.floor + art.kitCourses * TILE : null;
}

// the zone left under open sky is cut off at its own screen's foot for a ride that asks (`cutsFoot`), or the
// ground that goes on under it would hide the wall the ride goes down
export const footLine = ({ art, offsetY }) => (art?.cutsFoot ? offsetY + VIEW_HEIGHT : null);

export function clipAboveLine(context, line) {
  if (line === null) {
    return;
  }

  context.beginPath();
  context.rect(0, line - FAR, VIEW_WIDTH, FAR);
  context.clip();
}

function openColumns({ scene, ride }) {
  const cameraX = ride.to.cameraX;
  const carrier = [ride.carrier.x - TILE * 3, ride.carrier.x + ride.carrier.width + TILE * 3];
  const columns = [];
  for (let x = cameraX - (cameraX % TILE); x < cameraX + VIEW_WIDTH; x += TILE) {
    const nearCarrier = x + TILE > carrier[0] && x < carrier[1];
    if (!nearCarrier && waterAt(scene.game.terrain, x + TILE / 2)) {
      columns.push(x - cameraX);
    }
  }

  return columns;
}

// above the line the arriving zone's open air shows the open sky, never the shaft's wall behind it
export function drawArrivingSky(painter, { view, scene, ride, art, progress, layout }) {
  const offsetY = layout.direction * (layout.scroll - layout.travel);
  const line = art?.openAir ? kitLine({ ride, art, offsetY }) : null;
  const columns = line === null ? [] : openColumns({ scene, ride });
  if (!columns.length || line <= 0) {
    return;
  }

  const { context } = painter;
  context.save();
  context.setTransform(RENDER_SCALE, 0, 0, RENDER_SCALE, 0, 0);
  context.beginPath();
  columns.forEach((x) => context.rect(x, 0, TILE, Math.min(line, VIEW_HEIGHT)));
  context.clip();
  drawOpenSky(painter, { view, scene, ride, art, progress });
  context.restore();
}
