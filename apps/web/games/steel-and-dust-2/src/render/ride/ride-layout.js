import { VIEW_HEIGHT } from '../../config.js';
import { rideDirection, rideProgress, riderDrift } from '../../sim/stage/ride-motion.js';
import { tiltOf } from '../../sim/stage/ride-swing.js';

// how far the picture has scrolled: a screen and the shaft between the two zones, all told
export function rideLayout(ride, art) {
  const shaftHeight = art?.shaft.height ?? 0;
  const progress = rideProgress(ride);
  const travel = VIEW_HEIGHT + shaftHeight;

  return {
    time: ride.time,
    progress,
    travel,
    shaftHeight,
    scroll: Math.round(progress * travel),
    direction: rideDirection(ride),
  };
}

// where the zones' cameras stand: still, the heroes going across the screen between them, or, for a
// ride that asks (`panned`), turned after the heroes, so nothing slides past the wall they climb
export function rideCameras(ride, art) {
  const { from, to } = ride;
  if (!art?.panned) {
    return [from.cameraX, to.cameraX];
  }

  const left = riderDrift(ride);

  return [from.cameraX + from.screenX - to.screenX - left, to.cameraX - left];
}

// a shaft that ends at the zone ahead (`endsAtArrival`) stands no higher than that zone's walk line
export function arrivalRow(ride, art, { scroll, travel, direction }) {
  if (!art?.shaft.endsAtArrival || direction < 0) {
    return null;
  }

  return scroll - travel + ride.to.floor;
}

const OVER_SCREEN = 8;

const skyRow = (offsetY) => -offsetY - OVER_SCREEN;

export function ropeSkyRow(carrier, { layout, offsetY }) {
  const sky = skyRow(offsetY);
  if (!Number.isFinite(carrier?.ropeTop)) {
    return sky;
  }

  const ahead = layout.direction * (layout.scroll - layout.travel);

  return Math.max(sky, ahead + carrier.ropeTop - offsetY);
}

// whether the pulley a rope hangs from has come into sight
export const ropeHeld = (skyY, offsetY) => skyY > skyRow(offsetY);

export function swayOf(carrier, tick) {
  const { amount = 0, period = 90 } = carrier?.sway ?? {};

  return Math.round(amount * Math.sin((tick / period) * Math.PI * 2));
}

const ROCKS_EVERY = 6 * Math.PI;

function rock({ amount, ticks: [from, to], every = ROCKS_EVERY }, time) {
  if (time < from || time >= to) {
    return 0;
  }

  const turn = ((time - from) / every) * Math.PI * 2;

  return Math.round(amount * (1 - (time - from) / (to - from)) * Math.sin(turn));
}

// a carrier with `bob` ({ amount, ticks: [from, to], every }, or a list of them) rocks on what just
// struck it, less and less
export const carrierBob = (bob, time) =>
  [bob ?? []].flat().reduce((sum, each) => sum + rock(each, time), 0);

// how far a carrier's left end stands under its middle as it tips: on what struck it (`tilts`, told as
// `bob` is), and on a deck that swings (sim/stage/ride-swing.js)
export const carrierTilt = (carrier, ride) => carrierBob(carrier?.tilts, ride.time) + tiltOf(ride);

export const lowerAt =
  ({ x, width }, tilt) =>
  (column) =>
    Math.round((tilt * (x + width / 2 - column)) / (width / 2));
