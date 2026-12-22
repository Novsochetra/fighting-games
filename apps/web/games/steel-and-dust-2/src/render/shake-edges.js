import { RENDER_SCALE, VIEW_HEIGHT, VIEW_WIDTH } from '../config.js';
import { missionOf } from '../sim/stage/mission.js';

const [WIDTH, HEIGHT] = [VIEW_WIDTH * RENDER_SCALE, VIEW_HEIGHT * RENDER_SCALE];

// each part of a ride draws a shake of its own, so there all four sides may be bare, as far as a
// shake goes
function rideReach({ camera, mode }) {
  const shaken = camera.shakeTime > 0 && mode !== 'pause' ? Math.ceil(camera.shakeAmount) : 0;
  const [across, down] = [camera.kickX, camera.kickY].map(
    (kick) => shaken + Math.abs(Math.round(kick)),
  );

  return { left: across, right: across, top: down, bottom: down };
}

export function bareStrips(game, shake) {
  if (!shake) {
    return rideReach(game);
  }

  return {
    left: Math.max(0, shake.x),
    right: Math.max(0, -shake.x),
    top: Math.max(0, shake.y),
    bottom: Math.max(0, -shake.y),
  };
}

// [the strip's own place in the picture beside it, and the turn that lays it over the bare one]
const turnsOf = ({ left, right, top, bottom }) => [
  { strip: [left, 0, left, HEIGHT], turn: [-1, 0, 0, 1, left, 0] },
  { strip: [WIDTH - 2 * right, 0, right, HEIGHT], turn: [-1, 0, 0, 1, WIDTH, 0] },
  { strip: [0, top, WIDTH, top], turn: [1, 0, 0, -1, 0, top] },
  { strip: [0, HEIGHT - 2 * bottom, WIDTH, bottom], turn: [1, 0, 0, -1, 0, HEIGHT] },
];

// a mission that asks (`shakeOverscan: 'edges'`) has the few columns and rows a shake leaves bare
// filled with the picture beside them, turned over: whatever layer ends at the screen's edge, and
// with no picture stretched. `shake` is the frame's own, or null on a ride
export function coverShakenEdges(context, { game, shake }) {
  if (missionOf(game)?.shakeOverscan !== 'edges') {
    return;
  }

  const strips = bareStrips(game, shake);
  const bare = Object.fromEntries(
    Object.entries(strips).map(([side, wide]) => [side, wide * RENDER_SCALE]),
  );

  context.save();
  context.globalAlpha = 1;
  context.globalCompositeOperation = 'source-over';
  for (const { strip, turn } of turnsOf(bare)) {
    const [, , wide, tall] = strip;
    if (wide > 0 && tall > 0) {
      context.setTransform(...turn);
      context.drawImage(context.canvas, ...strip, 0, 0, wide, tall);
    }
  }

  context.restore();
}
