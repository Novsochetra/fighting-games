import { VIEW_WIDTH } from '../../../config.js';
import { LAKE_PROP_SETS } from '../../../data/lake-prop-sets.js';
import { PLUG_CHUNKS, ROOF_BREAKS } from '../../../data/stone-breaks.js';
import { groundAt } from '../../../sim/stage/terrain.js';
import { drawDust } from './break-dust.js';
import { drawChunks } from './draw-chunks.js';

const MARGIN = 60;
// the great stones are down
const ROOF_STRIKES = 16;
const UNDERSIDE = 26;

export const isStone = (names, plank) => Boolean(names.stones?.includes(plank.look));

const near = ({ x }, cameraX) => x > cameraX - MARGIN && x < cameraX + VIEW_WIDTH + MARGIN;

const broken = (things, cameraX) =>
  (things ?? []).filter((thing) => thing.fellAt !== undefined && near(thing, cameraX));

function drawRoof(context, { plank, fx, image, game, mission }) {
  const age = game.tickCount - plank.fellAt;
  const floor = groundAt(game.terrain, plank.x);
  drawDust(context, fx, {
    ...{ name: 'stone-spill', x: plank.x, floor: plank.y + UNDERSIDE },
    ...{ age, until: floor },
  });
  drawChunks(context, { chunks: ROOF_BREAKS[plank.look], image, from: plank, age, game, mission });
  drawDust(context, fx, { name: 'dust-ring', x: plank.x, floor, age: age - ROOF_STRIKES });
  drawDust(context, fx, {
    name: 'stone-burst',
    x: plank.x - 6,
    floor,
    age: age - ROOF_STRIKES - 4,
  });
}

function drawPlug(context, { block, fx, image, game, mission }) {
  const age = game.tickCount - block.fellAt;
  const from = { x: block.x, y: block.floor };
  drawDust(context, fx, { name: 'dust-ring', x: block.x, floor: block.floor, age });
  drawChunks(context, { chunks: PLUG_CHUNKS, image, from, age, game, mission });
  drawDust(context, fx, { name: 'stone-burst', x: block.x, floor: block.floor, age: age - 2 });
}

export const chunksOf = ({ fallingBlocks, zoneScenes } = {}) =>
  zoneScenes?.fx?.[fallingBlocks?.chunks];

// what is left of the stones that broke on a road that has a sheet of chunks for them (`fallingBlocks.chunks`)
export function drawBroken(painter, { game, backdrop, mission, cameraX }) {
  const sheet = chunksOf(backdrop);
  if (!sheet?.ready) {
    return;
  }

  const scene = { fx: backdrop.zoneScenes.fx, image: sheet.image, game, mission };
  const names = LAKE_PROP_SETS[mission.lakeProps ?? 'lake'];
  for (const plank of broken(game.fallingPlanks, cameraX).filter((one) => isStone(names, one))) {
    drawRoof(painter.context, { plank, ...scene });
  }

  for (const block of broken(game.fallingBlocks, cameraX)) {
    drawPlug(painter.context, { block, ...scene });
  }
}
