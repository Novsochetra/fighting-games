import { RENDER_SCALE, VIEW_HEIGHT, VIEW_WIDTH } from '../config.js';
import { clamp } from '../lib/math.js';
import { missionOf } from '../sim/stage/mission.js';

// screen shake uses its own random draw each frame while the shake lasts
function shakeOffset(game) {
  const camera = game.camera;
  let x = 0;
  let y = 0;
  if (camera.shakeTime > 0 && game.mode !== 'pause') {
    x = Math.round((Math.random() * 2 - 1) * camera.shakeAmount);
    y = Math.round((Math.random() * 2 - 1) * camera.shakeAmount);
  }

  return { x: x + Math.round(camera.kickX), y: y + Math.round(camera.kickY) };
}

// round a point off the screen a zoom punch leaves the screen's edge on that side bare, so a mission that asks
// (`zoomOnScreen: true`) has it round the nearest point on the screen
function zoomPoint(game) {
  const { x, y } = game.camera.zoom;
  if (!missionOf(game)?.zoomOnScreen) {
    return { x, y };
  }

  return { x: clamp(x, 0, VIEW_WIDTH), y: clamp(y, 0, VIEW_HEIGHT) };
}

// a zoom punch scales every world layer around the impact point for a few frames
function zoomOf(game) {
  const { zoom } = game.camera;
  const scale = zoom.time > 0 ? 1 + zoom.amount * Math.pow(zoom.time / zoom.duration, 2) : 1;
  const { x, y } = zoomPoint(game);

  return { scale, x: x * (1 - scale), y: y * (1 - scale) };
}

// a mission that asks (`shakeOverscan: true`) widens its shaken layers by the shake around the
// screen's middle, so a shaken frame never shows a line of the still backdrop along the screen's
// edges; one that asks for `'edges'` has them covered with nothing stretched (shake-edges.js). The shake is
// stretched with the picture, so a hard one leaves a part of a pixel bare: one that asks for `'exact'` has it as it is
function overscanOf(game, shake) {
  const asked = missionOf(game)?.shakeOverscan;
  if ((!shake.x && !shake.y) || (asked !== true && asked !== 'exact')) {
    return null;
  }

  const x = 1 + (2 * Math.abs(shake.x)) / VIEW_WIDTH;
  const y = 1 + (2 * Math.abs(shake.y)) / VIEW_HEIGHT;

  return { x, y, shake: asked === 'exact' ? { x: shake.x / x, y: shake.y / y } : shake };
}

function overscanTransform(context, { scale, x, y, over }) {
  const [middleX, middleY] = [VIEW_WIDTH / 2, VIEW_HEIGHT / 2];
  const shiftX = RENDER_SCALE * (over.x * x + middleX * (1 - over.x));
  const shiftY = RENDER_SCALE * (over.y * y + middleY * (1 - over.y));

  context.setTransform(scale * over.x, 0, 0, scale * over.y, shiftX, shiftY);
}

// a ride lays each zone and the shaft between them `offsetY` down the screen
export function createCameraTransform(context, game, offsetY = 0) {
  const shake = shakeOffset(game);
  const zoom = zoomOf(game);
  const over = overscanOf(game, shake);
  const setLayer = (offsetX, shaken) => {
    const scale = RENDER_SCALE * zoom.scale;
    if (shaken && over) {
      const x = zoom.scale * offsetX + zoom.x + over.shake.x;
      const y = zoom.scale * offsetY + zoom.y + over.shake.y;
      overscanTransform(context, { scale, x, y, over });

      return;
    }

    const x = RENDER_SCALE * (zoom.scale * offsetX + zoom.x + (shaken ? shake.x : 0));
    const y = RENDER_SCALE * (zoom.scale * offsetY + zoom.y + (shaken ? shake.y : 0));
    context.setTransform(scale, 0, 0, scale, x, y);
  };

  // the shaken layer moved but never stretched: what is filled in code has soft edges at a scale between pixels
  setLayer.whole = (offsetX) => {
    const [x, y] = [offsetX + shake.x, offsetY + shake.y];
    context.setTransform(RENDER_SCALE, 0, 0, RENDER_SCALE, RENDER_SCALE * x, RENDER_SCALE * y);
  };

  // a drawer laying pieces of a shaken layer over a still one needs the shake itself
  setLayer.shake = shake;

  return setLayer;
}
