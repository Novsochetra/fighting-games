import { axesFrom, place } from '../lib/axes.js';
import { DEGREE, clamp } from '../lib/scalar.js';
import { add } from '../lib/vectors.js';
import { AIRCRAFT_MODELS } from '../models/aircraft/index.js';
import { bodyAxes, drawnSpot } from '../sim/jet.js';
import { panOf, tiltOf, turnHead, turnOf } from './look-round.js';

const NORTH_UP = [
  [1, 0, 0],
  [0, 0, 1],
  [0, -1, 0],
];

const CHASE_TILTS = [-75 * DEGREE, 40 * DEGREE];
export const HEAD_TILTS = [-24 * DEGREE, 70 * DEGREE];

// Upright, the view is taller than wide, so it opens up to show as much from side to side; the
// thumbs cover its foot, so what matters is moved up.
const LENSES = {
  chase: [
    { view: 60 * DEGREE, shift: 0.02 },
    { view: 74 * DEGREE, shift: -0.12 },
  ],
  cockpit: [
    { view: 64 * DEGREE, shift: -0.2 },
    { view: 88 * DEGREE, shift: -0.4 },
  ],
  top: [
    { view: 52 * DEGREE, shift: 0 },
    { view: 72 * DEGREE, shift: -0.12 },
  ],
};

const lensFor = (name, { portrait }) => LENSES[name][Number(portrait)];

// Close to the water the view drops back, or the wake would all lie behind it.
export function chasePose({ jet }, lag, { terrain, portrait, look }) {
  const pitch = lag.pitch * 0.9 - 0.035 - lag.lift * 0.1 - lag.skim * 0.03;
  const tilt = clamp(pitch + tiltOf(look, CHASE_TILTS), ...CHASE_TILTS);
  const bank = lag.bank * 0.34 * (1 - Math.abs(look.x));
  const axes = axesFrom(lag.heading + turnOf(look), tilt, bank);

  const room = (portrait ? 1.5 : 1) * (1 + lag.skim * 0.5);
  const arm = [lag.side, 5.5 * room + lag.lift * 5.6, -lag.back * room];
  const eye = add(drawnSpot(jet), place(axes, arm));
  eye[1] = Math.max(eye[1], terrain.height(eye[0], eye[2]) + 4);

  const { view, shift } = lensFor('chase', { portrait });

  return { eye, axes, view: view + lag.widen * 0.17, shift };
}

export function cockpitPose({ jet, aircraft }, lag, { portrait, look }) {
  const axes = bodyAxes(jet);
  const { eye } = AIRCRAFT_MODELS[aircraft.id] ?? AIRCRAFT_MODELS.hanuman;
  const { view, shift } = lensFor('cockpit', { portrait });

  return {
    eye: add(drawnSpot(jet), place(axes, eye)),
    axes: turnHead(axes, look, HEAD_TILTS),
    view: view + lag.widen * 0.09,
    shift,
  };
}

export function topPose({ jet }, lag, { portrait, look }) {
  const above = add(drawnSpot(jet), [lag.leadX, 190 + lag.widen * 28, lag.leadZ]);

  return { eye: add(above, panOf(look)), axes: NORTH_UP, ...lensFor('top', { portrait }) };
}

export function watchPose(spot, target, time) {
  const turn = time * 0.25;
  const eye = add(spot, [Math.sin(turn) * 60, 22, Math.cos(turn) * 60]);
  const look = target ?? spot;
  const [x, y, deep] = [look[0] - eye[0], look[1] - eye[1], look[2] - eye[2]];
  const axes = axesFrom(Math.atan2(x, deep), Math.atan2(y, Math.hypot(x, deep)), 0);

  return { eye, axes, view: 60 * DEGREE, shift: 0 };
}
