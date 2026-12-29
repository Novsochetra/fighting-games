import { drawGallop } from '../gallop/draw-gallop.js';
import { floorShown } from '../gallop/swimmers.js';
import { drawFloats } from '../flood/flood-floats.js';
import { wallsOn } from '../flood/flood-shores.js';
import { drawStrip } from '../flood/water-sheet.js';
import { clearFrame } from './clear-art.js';
import { planOf } from './clear-beds.js';
import { drawFar } from './clear-far.js';
import { drawLaps, drawMarks } from './clear-marks.js';
import { catchMirrors, layMirrors, mirrorLines } from './clear-mirror.js';
import { drawLine, linesOf } from './clear-line.js';
import { drawNear } from './clear-near.js';
import { isApart, openRuns, runsIn, wetRuns } from './clear-runs.js';
import { drawInto } from './clear-into.js';
import { clipTo, drawFace, drawNotch } from './clear-sheets.js';
import { bedOf, drawFloor, drawThings } from './lake-bed.js';
import { thingsAcross } from './line-cuts.js';
import { drawShoals, drawShoalsOver } from './shoals.js';
import { drawFalls, fallsOf, rimsOf, taperedRuns } from './weirs.js';

const placeOf = ({ game, mission }) => ({ terrain: game.terrain, mission });

const lookOf = ({ game, art, cameraX }) => ({ art, cameraX, tick: game.tickCount });

function bedsIn(scene) {
  const { game, art, backdrop, mission } = scene;
  const look = { ...lookOf(scene), game, pieces: backdrop.tiles?.dress, clear: floorShown(game) };

  return [...new Set(runsIn(scene).map(({ flood }) => flood))]
    .filter(({ basin }) => !basin)
    .map((flood) => [flood, { ...look, bed: bedOf(flood, { art, mission }) }]);
}

export function drawBehind(painter, scene) {
  // one drawn whole in its scene's dressing shows no face behind it
  const basins = wetRuns(scene)
    .filter(isApart)
    .filter(({ flood }) => flood.basin && flood.back !== false);
  for (const run of [...openRuns(scene), ...basins]) {
    const falls = run.flood.basin ? fallsOf(run.flood, placeOf(scene)) : [];
    const shown = falls.filter(({ x, side }) => x === (side < 0 ? run.from : run.to));
    taperedRuns(run, shown).forEach((part) => drawFace(painter.context, part, lookOf(scene)));
    const rims = run.flood.basin ? rimsOf(run, falls) : [];
    rims.forEach((rim) => drawNotch(painter.context, rim, lookOf(scene)));
  }

  for (const [flood, look] of bedsIn(scene)) {
    drawThings(painter.context, flood, { ...look, behind: true });
  }
}

function drawWet(context, { run, line, walls, image }) {
  for (const { from, to, top } of walls) {
    const wall = clipTo(run, { from, to });
    const span = wall && clipTo(wall, line);
    if (span) {
      const rows = Math.min(image.height, run.row - top);
      drawStrip(context, image, { ...span, y: run.row - rows, top: image.height - rows });
    }
  }
}

function watersIn(scene) {
  const place = placeOf(scene);

  return wetRuns(scene).map((run) => {
    const { stretches, edges, row } = planOf(run.flood, place);

    return { run, stretches, edges, lines: linesOf(stretches, row) };
  });
}

function drawWetFeet(painter, scene) {
  const wet = clearFrame(scene.art, 'flood-wet');
  const waters = wet ? watersIn(scene) : [];
  for (const { run, lines } of waters.filter((water) => isApart(water.run))) {
    const zone = scene.mission.zones[run.flood.zone];
    const walls = wallsOn(run, { terrain: scene.game.terrain, zone });
    for (const line of lines) {
      drawWet(painter.context, { run, line, walls, image: wet.image });
    }
  }
}

// what lies in a basin is there while it is dry too, aground on its bed
export function drawOnWalls(painter, scene) {
  drawWetFeet(painter, scene);
  for (const [flood, look] of bedsIn(scene)) {
    drawFloor(painter.context, flood, look);
    if (flood.lake) {
      drawGallop(painter, scene, 'floor');
    }

    drawThings(painter.context, flood, look);
  }

  const { game, backdrop, mission, cameraX } = scene;
  const look = { tiles: backdrop.tiles, halo: backdrop.zoneScenes?.halo, tick: game.tickCount };
  for (const flood of new Set(runsIn(scene).map((run) => run.flood))) {
    const zone = mission.zones[flood.zone];
    drawFloats(painter.context, { flood, zone, terrain: game.terrain, cameraX, ...look });
  }
}

const acrossOf = ({ run }, { game, backdrop, mission }) =>
  thingsAcross(
    run.flood,
    { game, tiles: backdrop.tiles, zone: mission.zones[run.flood.zone] },
    run.row,
  );

export function drawBefore(painter, scene) {
  const { context } = painter;
  // over whatever a scene's air has laid on its own walls, and under the tint
  for (const [, under] of bedsIn(scene)) {
    drawShoals(context, under.bed.shoals, { ...under, left: under.bed.left });
  }

  const look = lookOf(scene);
  const sheets = watersIn(scene);
  const waters = sheets
    .filter(({ run }) => isApart(run))
    .map((water) => ({ ...water, things: acrossOf(water, scene) }));
  const panes = catchMirrors(context, mirrorLines(waters), look);
  const { floods } = scene.game.terrain;
  sheets.forEach((sheet) => drawInto(painter, sheet, { ...look, floods }));
  for (const [, under] of bedsIn(scene)) {
    drawShoalsOver(context, under.bed.shoals, { ...under, left: under.bed.left });
  }

  layMirrors(context, panes);
  waters.forEach((water) => drawLine(context, water, look));

  for (const { run, edges } of waters) {
    drawLaps(context, { ...run, edges: run.fall === 0 ? edges : [] }, look);
    if (run.flood.basin) {
      drawFalls(context, fallsOf(run.flood, placeOf(scene)), look);
    }
  }

  const { game, art } = scene;
  drawMarks(context, new Set(sheets.map(({ run }) => run.flood)), { game, art });
}

// the far water and the nearest are the zone's own: a basin has none of either
export function drawBack(painter, scene) {
  drawFar(painter, openRuns(scene), lookOf(scene));
}

export function drawFront(painter, scene) {
  drawNear(painter, openRuns(scene), lookOf(scene));
}
