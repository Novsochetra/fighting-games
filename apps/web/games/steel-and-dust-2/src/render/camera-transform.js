import { RENDER_SCALE, VIEW_HEIGHT, VIEW_WIDTH } from '../config.js';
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

// a zoom punch scales every world layer around the impact point for a few frames
function zoomOf(camera) {
  const { zoom } = camera;
  const scale = zoom.time > 0 ? 1 + zoom.amount * Math.pow(zoom.time / zoom.duration, 2) : 1;

  return { scale, x: zoom.x * (1 - scale), y: zoom.y * (1 - scale) };
}

// a mission that asks (`shakeOverscan: true`) widens its shaken layers by the shake around the
// screen's middle, so a shaken frame never shows a line of the still backdrop along the screen's
// edges; one that asks for `'edges'` has them covered with nothing stretched (shake-edges.js)
function overscanOf(game, shake) {
  if ((!shake.x && !shake.y) || missionOf(game)?.shakeOverscan !== true) {
    return null;
  }

  return {
    x: 1 + (2 * Math.abs(shake.x)) / VIEW_WIDTH,
    y: 1 + (2 * Math.abs(shake.y)) / VIEW_HEIGHT,
  };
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
  const zoom = zoomOf(game.camera);
  const over = overscanOf(game, shake);
  const setLayer = (offsetX, shaken) => {
    const scale = RENDER_SCALE * zoom.scale;
    if (shaken && over) {
      const x = zoom.scale * offsetX + zoom.x + shake.x;
      const y = zoom.scale * offsetY + zoom.y + shake.y;
      overscanTransform(context, { scale, x, y, over });

      return;
    }

    const x = RENDER_SCALE * (zoom.scale * offsetX + zoom.x + (shaken ? shake.x : 0));
    const y = RENDER_SCALE * (zoom.scale * offsetY + zoom.y + (shaken ? shake.y : 0));
    context.setTransform(scale, 0, 0, scale, x, y);
  };

  // a drawer laying pieces of a shaken layer over a still one needs the shake itself
  setLayer.shake = shake;

  return setLayer;
}
