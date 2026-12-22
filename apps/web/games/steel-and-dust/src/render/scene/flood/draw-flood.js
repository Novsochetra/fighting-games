import { VIEW_WIDTH } from '../../../config.js';
import { drawFloats } from './flood-floats.js';
import { coatsOn, lookAt } from './flood-looks.js';
import { drawLaps, drawMarks } from './flood-marks.js';
import { catchMirror, layMirror } from './flood-mirror.js';
import { floodRuns } from './flood-runs.js';
import { drawBack, drawBehind, drawBody, drawSurface } from './flood-sheets.js';
import { edgesOn, wallsOn } from './flood-shores.js';
import { drawStrip, layStrip } from './water-sheet.js';

const SLOSH = { reach: 2.4, period: 34 };
const FROTH = { name: 'froth', over: 3, period: 15 };

const lookOf = ({ game, art, cameraX }) => ({
  art,
  cameraX,
  tick: game.tickCount,
  floods: game.terrain.floods,
  main: lookAt(art, game.terrain.floods, cameraX + VIEW_WIDTH / 2),
});

const coatsIn = ({ game, art }, runs) => coatsOn(art, game.terrain.floods, runs);

const isFlooded = ({ game, art }) => Boolean(art && game.terrain.floods?.length);

const runsIn = ({ game, cameraX }) => floodRuns(game.terrain, cameraX);

export function drawFloodBehind(painter, scene) {
  if (isFlooded(scene)) {
    drawBehind(painter, coatsIn(scene, runsIn(scene)), lookOf(scene));
  }
}

const within = ({ from, to }, run) => ({
  from: Math.max(from, run.from),
  to: Math.min(to, run.to),
});

function drawWet(context, walls, { run, image }) {
  for (const wall of walls) {
    const span = within(wall, run);
    if (span.to > span.from) {
      const rows = Math.min(image.height, run.row - wall.top);
      drawStrip(context, image, { ...span, y: run.row - rows, top: image.height - rows });
    }
  }
}

function drawFroth(context, walls, { run, image, tick }) {
  const shift = Math.round(SLOSH.reach * Math.sin(tick / SLOSH.period));
  const { name, over, period } = FROTH;
  for (const wall of walls) {
    const span = within(wall, run);
    layStrip(context, image, { ...span, name, y: run.row - over, shift, time: tick / period });
  }
}

const placeOf = ({ game, mission }, { flood }) => ({
  terrain: game.terrain,
  zone: mission.zones[flood.zone],
});

// over the road's walls and under whatever stands before them: their wet foot, and what floats
export function drawFloodOnWalls(painter, scene) {
  if (!isFlooded(scene)) {
    return;
  }

  const { game, art, backdrop, mission, cameraX } = scene;
  const runs = runsIn(scene);
  for (const run of art.wet.ready ? runs : []) {
    drawWet(painter.context, wallsOn(run, placeOf(scene, run)), { run, image: art.wet.image });
  }

  const look = { tiles: backdrop.tiles, halo: backdrop.zoneScenes?.halo, tick: game.tickCount };
  for (const flood of new Set(runs.map((run) => run.flood))) {
    const zone = mission.zones[flood.zone];
    drawFloats(painter.context, { flood, zone, terrain: game.terrain, cameraX, ...look });
  }
}

function drawShores(context, scene, { runs, image, tick }) {
  for (const run of runs) {
    const place = placeOf(scene, run);
    drawFroth(context, wallsOn(run, place), { run, image, tick });
    drawLaps(context, { ...run, edges: edgesOn(run, place) }, { image, tick });
  }
}

// before the road and the fighters: the water, what it mirrors, what plays on it and what stirs it
export function drawFloodBefore(painter, scene) {
  if (!isFlooded(scene)) {
    return;
  }

  const { context } = painter;
  const look = lookOf(scene);
  const runs = runsIn(scene);
  const coats = coatsIn(scene, runs);
  const mirror = catchMirror(context, runs, look);
  drawBody(painter, coats, look);
  layMirror(context, mirror, look);
  drawSurface(painter, { coats, runs }, look);

  const image = look.main?.image;
  if (image) {
    const { game } = scene;
    drawShores(context, scene, { runs, image, tick: look.tick });
    drawMarks(context, new Set(runs.map((run) => run.flood)), { game, image });
  }
}

// on a ride the zones' own bands bring their water with them, and the far water would hang still
export function drawFloodBack(painter, scene) {
  if (isFlooded(scene) && !scene.riding) {
    drawBack(painter, coatsIn(scene, runsIn(scene)), lookOf(scene));
  }
}
