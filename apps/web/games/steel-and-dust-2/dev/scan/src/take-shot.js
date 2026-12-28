import { RENDER_SCALE, VIEW_HEIGHT, VIEW_WIDTH } from '../../../src/config.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { createCameraTransform } from '../../../src/render/camera-transform.js';
import { drawScene } from '../../../src/render/draw-scene.js';
import { createPainter } from '../../../src/render/painter.js';
import { drawFight } from '../../../src/render/render-frame.js';
import { drawGround } from '../../../src/render/scene/ground.js';
import { scenePalette } from '../../../src/render/scene/scene-palette.js';
import { steadyCamera } from '../../tour/src/editor/live-mission.js';
import { rideOf } from '../../tour/src/marks/mark-places.js';
import { seekRide } from '../../tour/src/timeline/ride-preview.js';
import { rideArt, rideTop } from '../../tour/src/timeline/ride-space.js';
import { seekTo } from '../../tour/src/timeline/seek.js';
import { bareGame } from './bare-looks.js';
import { SHOT_TICK, fixRandom } from './fixed-moment.js';
import { smallPicture } from './small-picture.js';

const HERO_ON_SCREEN = 0.42;

function sceneOf({ game, look }) {
  const { mission, backdrop } = look;
  const cameraX = Math.round(game.camera.x);

  return { game: bareGame(game), backdrop, mission, theme: mission.theme, cameraX };
}

// the renderer asks for the mission by its index, so the bare one stands in the list while it draws
function withMission(mission, draw) {
  const own = MISSIONS[mission.index];
  MISSIONS[mission.index] = mission;
  try {
    draw();
  } finally {
    MISSIONS[mission.index] = own;
  }
}

function drawPlain({ game, view, looks }) {
  const { painter } = view;
  const scene = sceneOf({ game, look: looks.plain });
  const backdrops = { ...view.backdrops, [scene.theme]: scene.backdrop };
  const setLayer = createCameraTransform(painter.context, game);
  withMission(scene.mission, () =>
    drawScene(painter, { view: { ...view, backdrops }, setLayer, scene }),
  );
}

function drawBareGround({ game, view, looks }) {
  const scene = sceneOf({ game, look: looks.ground });
  const colors = { ...scenePalette(scene.theme).ground, grass: null };
  createCameraTransform(view.painter.context, game)(-scene.cameraX, false);
  drawGround(view.painter, {
    ...scene,
    colors,
    tick: game.tickCount,
    terrain: game.terrain,
  });
}

const DRAW = {
  full: ({ game, view }) => drawFight(game, view),
  plain: drawPlain,
  ground: drawBareGround,
};

function standAt({ game, mission }, { zone, x, share }) {
  game.tickCount = SHOT_TICK;
  if (share === undefined) {
    seekTo(game, mission, x + VIEW_WIDTH * HERO_ON_SCREEN);
    Object.assign(game, { particles: [], effects: [] });
    game.camera.x = x;
  } else {
    seekRide(game, mission, { zone: rideOf(zone), share });
  }

  Object.assign(game, { hint: null, banner: null, fadeIn: 0 });
  steadyCamera(game.camera);
}

// a ride's screen stands where its last tick left it, which may be a pixel off the place asked for
function placeOf({ game, backdrop }, { y, share }) {
  const ride = game.stage.exit;

  return share === undefined ? y : rideTop(ride, rideArt(backdrop, ride));
}

export function takeShot(road, shot) {
  fixRandom(window);
  standAt(road, shot);

  const { createCanvas } = road.view.loaders;
  const canvas = createCanvas(VIEW_WIDTH * RENDER_SCALE, VIEW_HEIGHT * RENDER_SCALE);
  const context = canvas.getContext('2d');
  context.imageSmoothingEnabled = false;
  const painter = createPainter(context, createCanvas);
  DRAW[shot.kind]({ ...road, view: { ...road.view, painter } });

  return { ...smallPicture(canvas), y: placeOf(road, shot) };
}
