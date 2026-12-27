import { smoothstep } from '../../lib/math.js';
import { heroesOf } from '../../sim/coop/heroes.js';
import { createCameraTransform } from '../camera-transform.js';
import { drawFloorDust } from './floor-dust.js';
import { drawFramedFloor } from './framed-floor.js';
import { isDrawable } from './ride-art.js';

// a floor that gives in stone of its own (a ride's `breaks`), in `frames` (framed-floor.js) or in
// `pieces`: each sinks from its own share of the brace on, by its own rows and tilt, and once the brace
// is over they all drop
const FOOT = 2;
const RAGGED = 4;
const AHEAD = 0.3;
const GONE = 60;
const TURN_EVERY = 4;

const heldBy = (piece, middle, feet) =>
  feet.some((x) => {
    const left = middle + piece.x + RAGGED - FOOT;
    const right = middle + piece.x + piece.picture.image.width - RAGGED + FOOT;

    return x > left && x < right;
  });

// where the heroes stand on a floor of the zone they have left, as they are kept in the next one
export const feetOn = (game, { x, ride }) =>
  ride ? heroesOf(game).map((hero) => hero.x + x - ride.carrier.x) : [];

// how far down a piece is, and by how many rows its right side is lower than its left. The one a
// hero stands on stays under his feet until there is no floor left; then stone goes down ahead of
// the heroes, who fall as fast as the ride scrolls
export function pieceAt(piece, { ride, held, scroll = 0 }) {
  if (!ride) {
    return { down: 0, tilt: 0 };
  }

  const share = (ride.time / ride.brace - piece.from) / (1 - piece.from);
  const given = held ? 0 : smoothstep(share);

  const since = Math.max(0, ride.time - ride.brace);
  const turning = Math.sign(piece.tilt) * Math.floor(since / TURN_EVERY);

  return {
    down: Math.round(piece.sinks * given + scroll * (1 + AHEAD * piece.falls)),
    tilt: Math.round(piece.tilt * given) + turning,
  };
}

// turned a little by letting it down in steps, so no pixel of it is ever scaled
function drawTilted(context, image, { x, y, tilt }) {
  const steps = Math.abs(tilt) + 1;
  for (let i = 0; i < steps; i++) {
    const from = Math.round((image.width * i) / steps);
    const width = Math.round((image.width * (i + 1)) / steps) - from;
    const down = tilt < 0 ? steps - 1 - i : i;
    context.drawImage(image, from, 0, width, image.height, x + from, y + down, width, image.height);
  }
}

function drawPieces(painter, { pieces, middle, floor, ride, feet, scroll }) {
  pieces
    .filter((piece) => isDrawable(piece.picture))
    .forEach((piece) => {
      const { down, tilt } = pieceAt(piece, { ride, scroll, held: heldBy(piece, middle, feet) });
      const place = { x: middle + piece.x, y: floor - piece.rise + down, tilt };
      drawTilted(painter.context, piece.picture.image, place);
    });
}

export function drawBrokenFloor(painter, { breaks, hole, spot, ride, feet, look }) {
  if (breaks.frames) {
    drawFramedFloor(painter, { spot, floor: breaks, ride, ...look });

    return;
  }

  const middle = Math.round(spot.x + spot.width / 2);
  if (ride && isDrawable(hole?.picture)) {
    const { image } = hole.picture;
    painter.context.drawImage(image, middle - image.width / 2, spot.floor - hole.rise);
  }

  if (!ride || ride.time <= ride.brace) {
    drawPieces(painter, { ...breaks, middle, floor: spot.floor, ride, feet });
  }

  drawFloorDust(painter, { breaks, middle, floor: spot.floor, ride, ...look });
}

// its zone's band is cut at the screen it was, so the pieces that drop out of it are drawn with the
// ride, over the shaft they fall down
export function drawDroppedFloor(painter, { scene, ride, art, zone, scroll }) {
  const since = ride.time - ride.brace;
  if (!art?.breaks?.pieces || since <= 0 || since > GONE) {
    return;
  }

  const { context } = painter;
  const { game, mission } = scene;
  const { exit } = mission.zones[game.stage.zoneIndex];
  context.save();
  createCameraTransform(context, game, zone.offsetY)(-zone.cameraX, true);
  drawPieces(painter, {
    pieces: art.breaks.pieces,
    middle: Math.round(exit.x + exit.width / 2),
    floor: ride.from.floor,
    ride,
    feet: feetOn(game, { x: exit.x, ride }),
    scroll,
  });
  context.restore();
}
