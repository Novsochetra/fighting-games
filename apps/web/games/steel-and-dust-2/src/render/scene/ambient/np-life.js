import { VIEW_WIDTH } from '../../../config.js';
import { isConvoy } from '../../../sim/hazards/boat-motion.js';
import { drawFx } from './fx-sprite.js';
import { shareBesideBoss } from './np-boss-room.js';
import { isOpenWater } from './np-open-water.js';
import { placeOnPath } from './np-paths.js';
import { playingFrame } from './playing-frame.js';
import { waterRowAt } from './water-row.js';

// one `aboard` counts its x from the middle of the heroes' own raft; null where none crosses
function anchorOf({ aboard }, { game, zoneLeft = 0 }) {
  if (!aboard) {
    return 0;
  }

  const boat = game?.boats?.find(isConvoy);

  return boat ? Math.round(boat.x) - zoneLeft : null;
}

function viewOf(mover, { game, cameraX, zoneLeft = 0 }) {
  const hero = game?.player ? game.player.x - zoneLeft : null;

  return { cameraX, hero, parallax: mover.parallax ?? 1 };
}

// where a mover shows on this tick: on the screen (`left`) and in the zone (`x`)
export function placeMover(mover, air) {
  const anchor = anchorOf(mover, air);
  const view = viewOf(mover, air);
  const spot = anchor === null ? null : placeOnPath(mover.path, air.tick, view);
  if (!spot) {
    return null;
  }

  const x = spot.x + anchor;

  return { ...spot, x, left: spot.screen ? x : x - view.cameraX * view.parallax };
}

function frameOf({ frames, poses, period, phase }, tick, { share, pose }) {
  const shown = poses?.[pose] ?? frames;

  return share === undefined
    ? playingFrame({ frames: shown, period, phase }, tick)
    : shown[Math.min(shown.length - 1, Math.floor(share * shown.length))];
}

// a fish shows only while the water stands over it: an emptied pool has none till it fills again
function isDry({ wet }, { place, height }, { game, zoneLeft = 0 }) {
  if (!wet) {
    return false;
  }

  const line = waterRowAt(game, zoneLeft + place.x);

  return line === null || line > place.y - height / 2;
}

const lookOf = ({ alpha = 1, blend = 'source-over' }, place, { share = 1 }) => ({
  alpha: alpha * (place.alpha ?? 1) * share,
  blend,
  flip: place.direction < 0,
});

// a boss that lives in the pools has room to itself (np-boss-room.js)
const roomOf = (mover, { x, y }, air) =>
  (air.share ?? 1) * shareBesideBoss(air, { x: x + (air.zoneLeft ?? 0), y }, mover);

function drawMover(painter, mover, air) {
  const place = placeMover(mover, air);
  const name = place && frameOf(mover, air.tick, place);
  const image = air.sprites?.[name]?.image;
  if (!image || isDry(mover, { place, height: image.height }, air) || !isOpenWater(mover, air)) {
    return;
  }

  const x = Math.round(place.left) - (image.width >> 1);
  if (x >= VIEW_WIDTH || x + image.width <= 0) {
    return;
  }

  const y = Math.round(place.y) - (image.height >> 1);
  const share = roomOf(mover, place, air);
  if (share > 0) {
    drawFx(painter, air.sprites, name, { x, y, ...lookOf(mover, place, { ...air, share }) });
  }
}

export function drawNpLife(painter, air) {
  for (const mover of air.effect.movers) {
    drawMover(painter, mover, air);
  }
}
