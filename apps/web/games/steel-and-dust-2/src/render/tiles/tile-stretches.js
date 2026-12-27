import { VIEW_WIDTH } from '../../config.js';
import { drawLights } from '../scene/scene-lights.js';
import { sceneSpan } from '../scene/zone-scenes.js';
import { laidStretch } from './laid-stretches.js';
import { lapUnder } from './sheet-lap.js';
import { drawLampGlows } from './stone-light.js';
import { loadedStretch } from './stretch-ground.js';
import { roadMaterials } from './strip-neighbours.js';
import { drawDecks } from './tile-decks.js';
import { drawLive } from './tile-live.js';
import { drawWallHoles } from './wall-holes.js';

// a zone's tiled ground runs from the middle of the road before it to the middle of the road
// after, as its scenes do; a road a ride carries the heroes over belongs wholly to the zone the
// ride reaches, the pit or shaft its camera may show
function tileSpan(mission, index) {
  const { zones } = mission;
  const span = sceneSpan(mission, index);
  const from = zones[index - 1]?.exit ? zones[index - 1].right : span.from;
  const to = zones[index].exit && zones[index + 1] ? zones[index].right : span.to;

  return { from: Math.round(from), to: Math.round(to) };
}

// a lamp among the dressing flickers a good deal, as a flame in a niche does
const FLAME = 0.4;

function stretchOf(mission, tiles, index) {
  const { zones } = mission;
  const span = tileSpan(mission, index);
  const materials = roadMaterials(mission, index, { span, kits: tiles.kits });

  return loadedStretch(tiles, zones[index], { ...span, materials });
}

// a road's stretches stay as they are once all its pictures are in, so they are listed once
const roads = new WeakMap();

export function roadStretches(mission, tiles) {
  const known = tiles && roads.get(tiles);
  if (!tiles || known?.mission === mission) {
    return known?.stretches ?? [];
  }

  const found = mission.zones.map((_, index) => stretchOf(mission, tiles, index));
  const stretches = found.filter(Boolean);
  if (found.every((stretch, index) => stretch || !mission.zones[index].tiles)) {
    roads.set(tiles, { mission, stretches });
  }

  return stretches;
}

export const tileStretches = (mission, tiles, cameraX) =>
  roadStretches(mission, tiles).filter(
    ({ from, to }) => to > cameraX && from < cameraX + VIEW_WIDTH,
  );

export function drawTileStretches(painter, { stretches, terrain, tiles, cameraX, look }) {
  if (!tiles) {
    return;
  }

  for (const stretch of stretches) {
    const laid = laidStretch(tiles, terrain, { stretch, shade: look.shade });
    const { canvas, height, lights, live } = laid;
    const left = Math.max(stretch.from, cameraX);
    const width = Math.min(stretch.to, cameraX + VIEW_WIDTH) - left;
    const sourceX = left - stretch.from;

    painter.context.drawImage(canvas, sourceX, 0, width, height, left, 0, width, height);
    if (look.laps) {
      lapUnder(painter.context, { canvas, height, to: stretch.to });
    }

    drawLampGlows(painter.context, { glows: laid.glows, tick: look.tick, cameraX });
    drawWallHoles(painter.context, { holes: look.holes, stretch, tiles, laid });
    drawLights(painter.context, { halo: look.halo, lights, x: 0, tick: look.tick, flicker: FLAME });
    drawLive(painter.context, { live, look });
  }

  drawDecks(painter, { terrain, decks: tiles.decks, cameraX, fighters: look.fighters });
}
