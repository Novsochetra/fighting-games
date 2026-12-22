import { GUN } from '../data/rules.js';
import { place } from '../lib/axes.js';
import { add, scale } from '../lib/vectors.js';
import { AIRCRAFT_MODELS } from '../models/aircraft/index.js';
import { bodyAxes, drawnSpot } from './jet.js';

export function muzzleOf(seat) {
  const { gun } = AIRCRAFT_MODELS[seat.aircraft.id] ?? AIRCRAFT_MODELS.hanuman;

  return add(drawnSpot(seat.jet), place(bodyAxes(seat.jet), gun));
}

export const createTracer = (seat, { dir, reach }) => ({
  spot: muzzleOf(seat),
  dir,
  left: reach,
});

export function flyTracers(tracers, seconds) {
  const step = GUN.speed * seconds;

  return tracers
    .filter(({ left }) => left > 0)
    .map((tracer) => ({
      ...tracer,
      spot: add(tracer.spot, scale(tracer.dir, step)),
      left: tracer.left - step,
    }));
}
