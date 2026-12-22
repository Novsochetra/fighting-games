import { turnAxes } from '../lib/axes.js';
import { approach, mix, smooth } from '../lib/scalar.js';
import { add, blendVectors, normalize, scale, subtract } from '../lib/vectors.js';
import { drawnSpot } from '../sim/jet.js';
import { createLag, followJet } from './follow.js';
import { NO_LOOK } from './look-round.js';
import { chasePose, cockpitPose, topPose } from './poses.js';

export const VIEWS = ['chase', 'cockpit', 'top'];
const VIEW_SECONDS = 1;
const POSES = { chase: chasePose, cockpit: cockpitPose, top: topPose };

const blendPoses = (from, to, ease) => ({
  eye: blendVectors(from.eye, to.eye, ease),
  axes: turnAxes(from.axes, to.axes, ease),
  view: mix(from.view, to.view, ease),
  shift: mix(from.shift, to.shift, ease),
});

function shaken({ axes, ...pose }, size, time) {
  const [right, up, forward] = axes;
  const jolt = add(
    scale(right, Math.sin(time * 71) * size),
    scale(up, Math.sin(time * 57 + 2) * size),
  );

  return { ...pose, axes: [right, up, normalize(add(forward, jolt))] };
}

function createViews(startView, poseOf) {
  const state = { view: startView, last: startView, blend: 1, held: null };
  const easeOf = () => smooth(0, 1, state.blend);

  const pose = () => {
    const to = poseOf(VIEWS[state.view]);
    if (state.blend >= 1) {
      return to;
    }

    return blendPoses(state.held ? state.held() : poseOf(VIEWS[state.last]), to, easeOf());
  };

  const presence = (name) => {
    const arriving = VIEWS[state.view] === name ? easeOf() : 0;
    const before = state.presences?.[name] ?? Number(VIEWS[state.last] === name);

    return Math.min(1, arriving + before * (1 - easeOf()));
  };

  return {
    pose,
    presence,
    name: () => VIEWS[state.view],

    update: (seconds) => {
      state.blend = Math.min(1, state.blend + seconds / VIEW_SECONDS);
    },

    // A second press in the middle of a move starts from where the view is now, not a full view.
    next: (hold) => {
      const isMoving = state.blend < 1;
      state.presences = isMoving && Object.fromEntries(VIEWS.map((name) => [name, presence(name)]));
      state.held = isMoving ? hold(pose()) : null;
      state.last = state.view;
      state.view = (state.view + 1) % VIEWS.length;
      state.blend = 0;
    },
  };
}

export function createCameras(seat, { terrain, isPortrait, startView = 0 }) {
  let lag = createLag(seat.jet);
  let shake = 0;
  let watching = 0;
  let look = NO_LOOK;

  const views = createViews(startView, (name) =>
    POSES[name](seat, lag, { terrain, portrait: isPortrait(), look }),
  );

  const holdBesideJet = (pose) => {
    const offset = subtract(pose.eye, drawnSpot(seat.jet));

    return () => ({ ...pose, eye: add(offset, drawnSpot(seat.jet)) });
  };

  return {
    ...views,
    pose: (time) => shaken(views.pose(), shake * 0.012 + seat.jet.burner * 0.0013, time),
    next: () => views.next(holdBesideJet),

    look: () => look,

    update: (seconds, wanted = NO_LOOK) => {
      look = wanted;
      watching = Math.max(0, watching - seconds);
      shake = approach(shake, 0, 2.8, seconds);
      followJet(lag, seat.jet, { seconds, isWatching: watching > 0 });
      views.update(seconds);
    },

    restart: () => {
      lag = createLag(seat.jet);
    },

    // Lifts the chase view for a moment, so the jet does not hide what its missile hits.
    watch: () => {
      watching = 1.6;
    },

    shake: (amount) => {
      shake = Math.min(2.6, shake + amount);
    },
  };
}
