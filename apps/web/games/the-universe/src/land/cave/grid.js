import { along, dot, flatFrame, minus } from '../vectors.js';

export function gridOf(plan) {
  const { up, east, north } = flatFrame(plan.up);
  const axes = [east, up, north];

  return {
    axes,
    at: (spot) => axes.reduce((place, axis, i) => along(place, axis, spot[i]), plan.middle),
    from: (at) => axes.map((axis) => dot(minus(at, plan.middle), axis)),
  };
}
