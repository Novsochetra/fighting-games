import { VIEW_WIDTH } from '../../../config.js';
import { LAKE_LANES } from '../../../data/gallop-scenery.js';
import { drawStrip } from '../flood/water-sheet.js';

// how much of the way each lane of the lake goes by with: nothing on the horizon, all of it on the
// row the raft lies in
export function lanesOf({ horizon, foot, rows }) {
  let top = horizon + 1;

  return rows.map((height) => {
    const lane = { top, height, pace: (top + height / 2 - horizon) / (foot - horizon) };
    top += height;

    return lane;
  });
}

const LANES = lanesOf(LAKE_LANES);

// where the sun's road crosses a lane: wider the nearer the lane, its edges a little ragged
export function roadOf({ pace }, lane) {
  const { at, half } = LAKE_LANES.road;
  const [far, near] = half;
  const reach = far + (near - far) * pace;
  const ragged = ((lane * 5) % 7) - 3;

  return { from: Math.round(at - reach + ragged), to: Math.round(at + reach - ragged) };
}

// the ripples on the open lake, from the horizon to the raft: each lane of them slides past as fast
// as it is near, so the whole surface runs by and none of it stands behind the raft. They are faint
// but for those that cross the sun's road, which shine only while they are in it
export function drawLakeLanes({ context }, { effect, sprites, cameraX, game, share = 1 }) {
  const sheet = sprites?.[effect.name];
  if (!sheet?.ready) {
    return;
  }

  const gone = cameraX + (game?.gallop?.run.rush ?? 0);
  const [{ top: first }] = LANES;
  const { lit } = LAKE_LANES.road;
  context.globalAlpha = share;
  LANES.forEach((lane, i) => {
    const { top, height, pace } = lane;
    const strip = { y: top, top: top - first, rows: height, shift: -Math.round(gone * pace) };
    drawStrip(context, sheet.image, { ...strip, from: 0, to: VIEW_WIDTH });
    drawStrip(context, sheet.image, { ...strip, ...roadOf(lane, i), top: strip.top + lit });
  });

  context.globalAlpha = 1;
}
