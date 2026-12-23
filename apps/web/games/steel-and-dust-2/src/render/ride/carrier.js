import { drawCarrierDust, drawSwayingRope, ropeLean } from './carrier-life.js';
import { isDrawable } from './ride-art.js';
import { drawLights } from '../scene/scene-lights.js';
import { drawFx } from '../scene/ambient/fx-sprite.js';
import { lightLeft } from './open-day.js';

// a floor that lies under water (`sunk`) gives way there: until it has, it is drawn with the zone, the
// flood before it, and only then with the heroes it lets fall
export const bracesInZone = (art, ride) => Boolean(art?.carrier.sunk) && ride.time <= ride.brace;

// what hangs in a carrier may still swing once it has set the heroes down: `swings`, its pictures in turn
function swungTo({ rested, swings }, tick) {
  const swung = swings?.pictures[Math.floor(tick / swings.period) % swings.pictures.length];

  return isDrawable(swung) ? swung : rested;
}

// the picture a carrier shows: its `braced` one while the ride gathers itself to go (a cover
// sagging under the heroes), the last of its `frames` the ride has reached, its lit picture while it
// waits for the heroes, the one it has where it set them down (`rested`), or its own
function pictureOf(carrier, { lit, bracing, progress, arrived, tick = 0 }) {
  if (arrived && isDrawable(carrier.rested)) {
    return swungTo(carrier, tick);
  }

  if (bracing && isDrawable(carrier.braced)) {
    return carrier.braced;
  }

  const frames = carrier.frames.filter(
    (frame) => progress >= frame.at && isDrawable(frame.picture),
  );
  if (frames.length) {
    return frames[frames.length - 1].picture;
  }

  return lit && isDrawable(carrier.lit) ? carrier.lit : carrier.picture;
}

// a rope of its own picture (`rope`, a strip one turn long) repeats up from the knot, so it meets
// the knot on a whole turn wherever the top of the screen cuts it
function drawRopePicture(context, { image, x, skyY, footY }) {
  const left = Math.round(x - image.width / 2);
  for (let top = footY - image.height; top + image.height > skyY; top -= image.height) {
    const cut = Math.max(0, skyY - top);
    context.drawImage(
      image,
      0,
      cut,
      image.width,
      image.height - cut,
      left,
      top + cut,
      image.width,
      image.height - cut,
    );
  }
}

// a hanging carrier's ropes run from its knot up off the top of the screen, or to a pulley in sight
// (`held`), where one that `ropeStills` hangs straight down
function drawRopes(painter, { carrier, left, footY, skyY, held, colors, tick }) {
  (carrier.ropes ?? []).forEach((offset, index) => {
    const x = left + offset;
    if (isDrawable(carrier.rope)) {
      drawRopePicture(painter.context, { image: carrier.rope.image, x, skyY, footY });

      return;
    }

    if (carrier.ropeSway) {
      const lean = held && carrier.ropeStills ? 0 : ropeLean(carrier, { tick, index });
      drawSwayingRope(painter, { x, top: skyY, foot: footY, lean, colors });

      return;
    }

    painter.use(colors.ropeEdge).rect(x - 1, skyY, 3, footY - skyY);
    painter.use(colors.rope).rect(x, skyY, 1, footY - skyY);
  });
}

// once it has arrived there is no ride left to tell how far its lamp has paled
const lampShare = ({ daylight }, { progress, arrived }) =>
  daylight && arrived ? 0 : lightLeft(daylight, progress);

function drawGlow(painter, { carrier, left, topY, look }) {
  const tick = look.tick ?? 0;
  const day = lampShare(carrier, look);
  if (carrier.glow && look.halo && day > 0.5) {
    const lights = [[carrier.glow[0], topY + carrier.glow[1]]];
    drawLights(painter.context, { halo: look.halo, lights, x: left, tick });
  }

  // its painted lamp lights only once its zone is cleared (`lamp`, or else `lit`, as it waits for
  // the heroes and rides), or burns low till then (`alight`, that share of its light)
  const share = day * ((look.lamp ?? look.lit) ? 1 : (carrier.alight ?? 0));
  const glows = share ? (carrier.glows ?? []) : [];
  glows.forEach(({ name, at, size, alpha }, index) => {
    const [width, height] = size;
    const box = { x: left + at[0] - width / 2, y: topY + at[1] - height / 2, width, height };
    const strength = share * alpha * (0.9 + 0.1 * Math.sin(tick * 0.07 + index * 1.7));
    drawFx(painter, look.fx, name, { ...box, alpha: strength });
  });
}

// the carrier sits centred on its spot, its deck (`top`, the picture's row the heroes stand on)
// on the floor; `skyY` is the top of the screen in the same rows, `tick` and `gusting` what its
// ropes and dust move by
export function drawCarrier(painter, { carrier, spot, look, colors }) {
  const piece = pictureOf(carrier, look);
  if (!isDrawable(piece)) {
    return;
  }

  const { image } = piece;
  const left = Math.round(spot.x + (spot.width - image.width) / 2);
  const topY = spot.floor - (carrier.top ?? 0);
  const tick = look.tick ?? 0;

  // the ropes end at the top of the carrier's picture, where its knot or its rings are, or on the row of
  // its `knot`
  const ropes = { footY: topY + (carrier.knot ?? 2), skyY: look.skyY, held: look.held };
  drawRopes(painter, { carrier, left, ...ropes, colors, tick });

  painter.context.drawImage(image, left, topY);
  drawGlow(painter, { carrier, left, topY, look });

  const under = { left, width: image.width, bottom: topY + image.height };
  drawCarrierDust(painter, { carrier, under, tick, gusting: look.gusting, colors });
}
