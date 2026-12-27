import { VIEW_HEIGHT } from '../../config.js';
import { STREWN } from '../../data/stone-breaks.js';
import { floorBelow } from '../../sim/stage/terrain.js';
import { rideProgress } from '../../sim/stage/ride-motion.js';
import { drawDust } from '../scene/breaking/break-dust.js';
import { drawChunks } from '../scene/breaking/draw-chunks.js';
import { chunksOf } from '../scene/breaking/index.js';
import { pathAt } from './stone-path.js';

// no stone is seen to strike sooner than this before the heroes are down: its floor is still under the screen
const SEEN_FROM = 40;
const FAR = 480;

const risingOf = (ride, travel) => Math.round((1 - rideProgress(ride)) * travel);

// where one of the stones strikes the zone ahead and at what tick of the ride, or null if it never does
function strikeOf(stone, { ride, travel, terrain }) {
  for (let time = Math.max(ride.brace, ride.length - SEEN_FROM); time <= ride.length; time++) {
    const then = { ...ride, time };
    const { x, y } = pathAt(stone, then);
    const at = ride.to.cameraX + x;
    const floor = floorBelow(terrain, at, -Infinity);
    if (y + stone.half >= floor + risingOf(then, travel)) {
      return { stone, time, x: at, floor };
    }
  }

  return null;
}

const strikes = new WeakMap();

// they are the same all through a ride, so they are felt for once
export function strikesOf(each, way) {
  if (!strikes.has(way.ride)) {
    strikes.set(way.ride, each.map((stone) => strikeOf(stone, way)).filter(Boolean));
  }

  return strikes.get(way.ride);
}

// what is left of those that have struck by a tick of the ride, or of the time after it, in the zone's own pixels: dust
// off the floor, and pieces that hop and then lie there. `from`: the zone's first pixel that is no wall
export function drawStruck(context, { struck, time, scene, from }) {
  const { game, mission, backdrop } = scene;
  const image = chunksOf(backdrop)?.image;
  for (const { stone, time: at, x, floor } of struck.filter((one) => one.time <= time)) {
    const age = time - at;
    const { chunks, dust } = STREWN[stone.leaves];
    if (image) {
      drawChunks(context, { chunks, image, from: { x, y: floor }, age, game, mission });
    }

    drawDust(context, backdrop.zoneScenes?.fx, { name: dust, x, floor, age, from });
  }
}

export const pastTheWall = ({ wall = 0 }, ride) => ride.to.cameraX + wall;

// the stones that came down with him lie where they struck for as long as he is in the zone (`leavesStones` of its exit)
export function drawStrewn(painter, scene) {
  const { game, backdrop, cameraX } = scene;
  const { ride, at } = game.stage?.strewn ?? {};
  const art = ride && backdrop.rides?.[ride.art];
  if (!art?.breaks?.stones || Math.abs(ride.to.cameraX - cameraX) > FAR) {
    return;
  }

  const travel = VIEW_HEIGHT + art.shaft.height;
  const { stones } = art.breaks;
  const struck = strikesOf(stones.each, { ride, travel, terrain: game.terrain });
  const time = ride.length + game.tickCount - at;
  drawStruck(painter.context, { struck, time, scene, from: pastTheWall(stones, ride) });
}
