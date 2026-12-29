import { missionOf } from '../../../sim/stage/mission.js';
import { drawFx } from './fx-sprite.js';

// how long the arrow stands that a beaten zone puts up (`leaveZone` in sim/stage/zones.js)
const ARROW = 200;

// ticks since the raiders of the zone at `zoneLeft` were beaten: null while they hold the bar, and for
// ever once the arrow that calls the hero on has gone out
export function sinceWon(game, zoneLeft) {
  const zone = game ? missionOf(game).zones.findIndex(({ left }) => left === zoneLeft) : -1;
  if (zone < 0 || game.stage.zoneIndex <= zone) {
    return null;
  }

  return game.goArrowTime > 0 ? ARROW - game.goArrowTime : Infinity;
}

export function tollFrame({ frames, period }, since) {
  return since === null
    ? frames[0]
    : frames[Math.min(frames.length - 1, Math.floor(since / period))];
}

// the raiders' toll bar lies across the way until their camp has fallen, then swings up and lets the
// hero by; `x` is its picture's left end, `foot` the row it stands on
export function drawPbTollBar(painter, { effect, game, cameraX, zoneLeft = 0, sprites }) {
  const name = tollFrame(effect, sinceWon(game, zoneLeft));
  const image = sprites?.[name]?.image;
  if (image) {
    const spot = { x: effect.x - cameraX, y: effect.foot - image.height };
    drawFx(painter, sprites, name, { ...spot, blend: 'source-over' });
  }
}
