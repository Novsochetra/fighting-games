import { VIEW_HEIGHT, VIEW_WIDTH } from '../../config.js';
import { tileHash } from '../tiles/tile-cells.js';
import { drawFloorBirds } from './floor-birds.js';
import { isDrawable } from './ride-art.js';

// a floor that gives way (a ride's `breaks`) in pictures of the whole of it: how it lies there and how it
// breaks (`frames`, the first until the heroes stand on it, the others in turn while it braces), what is
// left of it at either end (`ends`), the cloud it bursts into (`burst`, a strip `width` a picture), and the
// broken floor under it, which looks down into the shaft (`lip`, `drop` px under the walk line)
const GRAINS = 5;
const GRAIN_FALL = 46;

const isGone = (ride) => Boolean(ride) && ride.time >= ride.brace;

// the shadow under a hero is drawn on a floor: where the ride's art has none left under them (`shadowless`), none is
export const isAloft = (art, ride) => Boolean(art?.shadowless) && isGone(ride);

export function frameAt(ride, count) {
  if (!ride) {
    return 0;
  }

  return Math.min(count - 1, 1 + Math.floor((ride.time / ride.brace) * (count - 1)));
}

// how far the middle has sunk under the heroes who stand on it
export function sagUnder(art, ride) {
  const { frames, sags = [] } = art?.breaks ?? {};
  if (!frames || ride.time >= ride.brace) {
    return 0;
  }

  return sags[frameAt(ride, frames.length)] ?? 0;
}

const leftOf = (spot, width) => Math.round(spot.x + spot.width / 2 - width / 2);

// dust runs out of its joints (`joints`, columns from the hole's left edge), in thin threads until it cracks
function drawTrickle(painter, { spot, floor, ride, tick, colors }) {
  const threads = ride ? floor.joints : floor.joints.slice(0, 2);
  painter.use(colors.dust);
  threads.forEach((joint, index) => {
    for (let grain = 0; grain < (ride ? GRAINS * 2 : GRAINS); grain++) {
      const seed = tileHash(joint, grain);
      const age = (tick * 1.4 + (seed % GRAIN_FALL) + index * 11) % GRAIN_FALL;
      const y = spot.floor + floor.under + Math.round((age * age) / GRAIN_FALL);
      painter.rect(spot.x + joint + (seed % 3) - 1, y, 1, seed % 4 ? 1 : 2);
    }
  });
}

function drawBurst(painter, { spot, burst, since }) {
  const frame = Math.floor(since / burst.period);
  const { image } = burst.picture;
  if (!isDrawable(burst.picture) || frame >= image.width / burst.width) {
    return;
  }

  const { width } = burst;
  const place = [leftOf(spot, width), spot.floor - burst.rise, width, image.height];
  painter.context.drawImage(image, frame * width, 0, width, image.height, ...place);
}

function drawLip(painter, { spot, lip }) {
  if (isDrawable(lip?.picture)) {
    const { image } = lip.picture;
    painter.context.drawImage(image, leftOf(spot, image.width), spot.floor + lip.drop);
  }
}

// on the ride the lip goes on below the `edge` its zone's picture is cut at, over the shaft
export function drawLipUnder(painter, { floor, ride, zoneTop }) {
  const edge = zoneTop + VIEW_HEIGHT;
  const { context } = painter;
  const spot = {
    x: ride.from.screenX,
    width: ride.carrier.width,
    floor: ride.from.floor + zoneTop,
  };

  context.save();
  context.beginPath();
  context.rect(0, edge, VIEW_WIDTH, VIEW_HEIGHT);
  context.clip();
  drawLip(painter, { spot, lip: floor.lip });
  context.restore();
}

export function drawFramedFloor(painter, { spot, floor, ride = null, tick, colors, lit = false }) {
  const gone = isGone(ride);
  const picture = gone ? floor.ends : floor.frames[frameAt(ride, floor.frames.length)];
  if (!isDrawable(picture)) {
    return;
  }

  const { image } = picture;
  drawLip(painter, { spot, lip: floor.lip });
  if (!gone && (ride || lit)) {
    drawTrickle(painter, { spot, floor, ride, tick, colors });
  }

  painter.context.drawImage(image, leftOf(spot, image.width), spot.floor - floor.rise);
  if (floor.birds) {
    drawFloorBirds(painter, { spot, birds: floor.birds, ride, tick });
  }

  if (gone) {
    drawBurst(painter, { spot, burst: floor.burst, since: ride.time - ride.brace });
  }
}
