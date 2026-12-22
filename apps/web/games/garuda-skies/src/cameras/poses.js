import { axesFrom, place } from '../lib/axes.js';
import { DEGREE } from '../lib/scalar.js';
import { add } from '../lib/vectors.js';
import { AIRCRAFT_MODELS } from '../models/aircraft/index.js';
import { bodyAxes, drawnSpot } from '../sim/jet.js';

const NORTH_UP = [
  [1, 0, 0],
  [0, 0, 1],
  [0, -1, 0],
];

// Close to the water the view drops back, or the wake would all lie behind it.
export function chasePose({ jet }, lag, { terrain, portrait }) {
  const pitch = lag.pitch * 0.9 - 0.035 - lag.lift * 0.1 - lag.skim * 0.03;
  const axes = axesFrom(lag.heading, pitch, lag.bank * 0.34);
  const room = (portrait ? 1.5 : 1) * (1 + lag.skim * 0.5);
  const arm = [lag.side, 5.5 * room + lag.lift * 5.6, -lag.back * room];
  const eye = add(drawnSpot(jet), place(axes, arm));
  eye[1] = Math.max(eye[1], terrain.height(eye[0], eye[2]) + 4);

  return { eye, axes, view: 60 * DEGREE + lag.widen * 0.17, shift: 0.02 };
}

export function cockpitPose({ jet, aircraft }, lag) {
  const axes = bodyAxes(jet);
  const { eye } = AIRCRAFT_MODELS[aircraft.id] ?? AIRCRAFT_MODELS.hanuman;

  return {
    eye: add(drawnSpot(jet), place(axes, eye)),
    axes,
    view: 64 * DEGREE + lag.widen * 0.09,
    shift: -0.2,
  };
}

export function topPose({ jet }, lag) {
  const spot = drawnSpot(jet);
  const up = 190 + lag.widen * 28;

  return {
    eye: [spot[0] + lag.leadX, spot[1] + up, spot[2] + lag.leadZ],
    axes: NORTH_UP,
    view: 52 * DEGREE,
    shift: 0,
  };
}

export function watchPose(spot, target, time) {
  const turn = time * 0.25;
  const eye = add(spot, [Math.sin(turn) * 60, 22, Math.cos(turn) * 60]);
  const look = target ?? spot;
  const [x, y, deep] = [look[0] - eye[0], look[1] - eye[1], look[2] - eye[2]];
  const axes = axesFrom(Math.atan2(x, deep), Math.atan2(y, Math.hypot(x, deep)), 0);

  return { eye, axes, view: 60 * DEGREE, shift: 0 };
}
