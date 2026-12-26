import {
  CUE_SPANS_MS,
  LOOP_SPANS_MS,
  SHIP_CUE_SPANS_MS,
  SHIP_LOOP_SPANS_MS,
  SONG_SPANS_MS,
  SOUND_FOLDER,
  STORY_SPANS_MS,
} from '../data/sounds.js';
import { eased } from './mix.js';
import { createTeller } from './teller.js';

const SONG_FADE = 2.4;
const LOOP_FADE = 0.45;
const SHIP_FADE = 0.3;
const RATE_STEP = 0.004;
const TOO_SOFT = 0.003;

function createChannel(howl, sprite, fade) {
  const state = { id: null, level: 0 };

  return {
    follow(target, dt) {
      const level = eased(state.level, target, dt, fade);
      if (level === state.level) {
        return;
      }

      if (state.id === null) {
        state.id = howl().play(sprite);
      } else if (state.level === 0) {
        howl().play(state.id);
      }

      state.level = level;
      howl().volume(level, state.id);
      if (level === 0) {
        howl().pause(state.id);
      }
    },
  };
}

// a paused loop that changed its rate can come back past its own end, so this one starts anew
function createShipChannel(howl, sprite) {
  const state = { id: null, level: 0, rate: 1 };

  const turnTo = (rate) => {
    if (Math.abs(rate - state.rate) > RATE_STEP) {
      state.rate = rate;
      howl().rate(rate, state.id);
    }
  };

  return {
    follow(target, rate, dt) {
      const level = eased(state.level, target < TOO_SOFT ? 0 : target, dt, SHIP_FADE);
      if (level === 0) {
        if (state.id !== null) {
          howl().stop(state.id);
        }

        Object.assign(state, { id: null, level: 0, rate: 1 });
        return;
      }

      state.id ??= howl().play(sprite);
      if (level !== state.level) {
        state.level = level;
        howl().volume(level, state.id);
      }

      turnTo(rate);
    },
  };
}

const lazy = (make) => {
  let made = null;

  return () => (made ??= make());
};

export function createPlayer({ Howl, Howler }) {
  const load = (name, sprite) => new Howl({ src: [`${SOUND_FOLDER}${name}.mp3`], sprite });
  const cues = load('cues', CUE_SPANS_MS);
  const loops = lazy(() => load('loops', LOOP_SPANS_MS));
  const ship = lazy(() => load('ship', { ...SHIP_LOOP_SPANS_MS, ...SHIP_CUE_SPANS_MS }));

  const songChannels = Object.entries(SONG_SPANS_MS).map(([name, [start, length]]) => {
    const song = lazy(() => load(name, { whole: [start, length, true] }));

    return [name, createChannel(song, 'whole', SONG_FADE)];
  });
  const loopChannels = Object.keys(LOOP_SPANS_MS).map((name) => [
    name,
    createChannel(loops, name, LOOP_FADE),
  ]);
  const shipChannels = Object.keys(SHIP_LOOP_SPANS_MS).map((name) => [
    name,
    createShipChannel(ship, name),
  ]);

  return {
    teller: createTeller({ load: (name) => load(name, STORY_SPANS_MS[name]) }),

    mute: (isMuted) => Howler.mute(isMuted),

    cue(name, volume) {
      const howl = SHIP_CUE_SPANS_MS[name] ? ship() : cues;
      howl.volume(volume, howl.play(name));
    },

    follow({ song, music, levels, rates, effects }, dt) {
      songChannels.forEach(([name, channel]) => channel.follow(name === song ? music : 0, dt));
      loopChannels.forEach(([name, channel]) => channel.follow(levels[name] * effects, dt));
      shipChannels.forEach(([name, channel]) =>
        channel.follow(levels[name] * effects, rates[name] ?? 1, dt),
      );
    },
  };
}
