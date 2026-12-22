import { hoverOf } from './tile-hover.js';
import { flightFrame, flightPath } from './tile-taking-off.js';

const FLIGHT = { rests: 1, restPeriod: 16, wings: 2, speed: 3, rise: 2, ticks: 90 };

// how long ago what stands over it began to come down on it, or null while nothing does
function warnedFor({ art, left }, falls = []) {
  const middle = left + art.image.width / 2;

  return falls.find(({ from, to }) => middle >= from && middle < to)?.since ?? null;
}

// a bird or a dragonfly where a tower will land (`flees`) rests till the tower gives way, then is off
// up the road before it is under it, and is not seen again while the tower lies there
export function drawFleeing(context, { piece, look }) {
  const { art, left, top } = piece;
  const flight = { ...FLIGHT, ...art.flees, period: art.period };
  const since = warnedFor(piece, look.falls);
  if (since !== null && since >= flight.ticks) {
    return;
  }

  const index = flightFrame({ ...flight, frames: art.frames.length }, { tick: look.tick, since });
  const frame = art.frames[index];
  if (!frame?.ready) {
    return;
  }

  const leap = (art.frames.length - flight.rests - flight.wings) * flight.period;
  const { across, up } = flightPath(flight, since === null ? 0 : since - leap);
  const [dx, dy] = hoverOf(piece, look.tick);
  context.drawImage(frame.image, left + dx + across, top + dy - up);
}
