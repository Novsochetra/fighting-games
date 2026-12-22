import { axesFrom } from '../lib/axes.js';
import { clamp, mix, turnBetween } from '../lib/scalar.js';
import { offsetBetween } from '../lib/wrapped.js';

const BEHIND_MS = 110;
const LONGEST_GUESS_MS = 260;
const KEPT = 12;

const EASED = ['pitch', 'bank', 'speed', 'turnRate', 'burner', 'hull'];

function between(from, to, share) {
  const state = { ...to };
  for (const name of EASED) {
    state[name] = mix(from[name], to[name], share);
  }

  const [stepX, stepY, stepDeep] = offsetBetween([from.x, from.y, from.z], [to.x, to.y, to.z]);
  const isOneRoll = from.rollLeft >= to.rollLeft;

  return Object.assign(state, {
    x: from.x + stepX * share,
    y: from.y + stepY * share,
    z: from.z + stepDeep * share,
    heading: from.heading + turnBetween(from.heading, to.heading) * share,
    rollLeft: isOneRoll ? mix(from.rollLeft, to.rollLeft, share) : to.rollLeft,
  });
}

// Past the newest news a jet flies on the way it was going, for a quarter of a second at most.
function beyond(state, late) {
  const seconds = clamp(late, 0, LONGEST_GUESS_MS) / 1000;
  const heading = state.heading + state.turnRate * seconds;
  const [, , forward] = axesFrom(heading, state.pitch, 0);
  const reach = state.speed * seconds;

  return {
    ...state,
    heading,
    x: state.x + forward[0] * reach,
    y: state.y + forward[1] * reach,
    z: state.z + forward[2] * reach,
  };
}

// News of a far jet comes in jumps, a little late, so it is played back a tenth of a second behind.
export function createTrack(now) {
  const news = [];

  const stateNow = () => {
    const at = now() - BEHIND_MS;
    const next = news.findIndex((item) => item.at >= at);
    if (next < 0) {
      const last = news[news.length - 1];

      return beyond(last.state, at - last.at);
    }

    if (next === 0) {
      return news[0].state;
    }

    const [from, to] = [news[next - 1], news[next]];

    return between(from.state, to.state, (at - from.at) / Math.max(1, to.at - from.at));
  };

  return {
    hear: (state, at) => {
      if (news.length && at <= news[news.length - 1].at) {
        return;
      }

      news.push({ state, at });
      news.splice(0, news.length - KEPT);
    },

    now: () => (news.length ? stateNow() : null),
  };
}
