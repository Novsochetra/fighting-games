import { RENDER_SCALE, VIEW_HEIGHT } from '../../config.js';
import { plateLeft } from '../scene/plate-picture.js';
import { zonePlate } from '../scene/zone-plates.js';
import { sceneSpan } from '../scene/zone-scenes.js';

const PLAIN_ROWS = 16;

function layStrip(context, { image, x, rows, bottom, turned }) {
  context.save();
  context.translate(0, turned ? bottom : bottom - rows);
  if (turned) {
    context.scale(1, -1);
  }

  context.drawImage(image, 0, 0, image.width, rows, x, 0, image.width, rows);
  context.restore();
}

// the zone's far sky goes on `rows` over the top of its band (`top`, a row of the screen), from the
// plain rows at its plate's top (the rows a plate set down mirrors over its top, which must be
// plain sky), turned over and back again in turn so each strip meets the one under it on the same
// row; only sky, never what stands in the zone, which would show turned over
export function drawSkyAbove(painter, { scene, index, cameraX, top, rows }) {
  const plate = zonePlate(scene.backdrop.zoneScenes, scene.mission.zones[index]);
  const shown = top > 0 && top - rows < VIEW_HEIGHT;
  if (!plate?.ready || rows <= 0 || !shown) {
    return;
  }

  const strip = plate.offsetY || PLAIN_ROWS;
  const x = plateLeft(plate, { span: sceneSpan(scene.mission, index), cameraX });
  const { context } = painter;
  context.save();
  context.setTransform(RENDER_SCALE, 0, 0, RENDER_SCALE, 0, 0);
  for (let laid = 0, turned = !plate.offsetY; laid < rows; laid += strip, turned = !turned) {
    layStrip(context, { image: plate.image, x, rows: strip, bottom: top - laid, turned });
  }

  context.restore();
}
