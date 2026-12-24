import {
  CUE_SPANS_MS,
  LOOP_SPANS_MS,
  SONG_SPANS_MS,
  SOUND_FOLDER,
  STORY_SPANS_MS,
} from '../data/sounds.js';
import { eased } from './mix.js';
import { createTeller } from './teller.js';

const SONG_FADE = 2.4;
const LOOP_FADE = 0.45;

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

const lazy = (make) => {
  let made = null;

  return () => (made ??= make());
};

export function createPlayer({ Howl, Howler }) {
  const load = (name, sprite) => new Howl({ src: [`${SOUND_FOLDER}${name}.mp3`], sprite });
  const cues = load('cues', CUE_SPANS_MS);
  const loops = lazy(() => load('loops', LOOP_SPANS_MS));

  const songChannels = Object.entries(SONG_SPANS_MS).map(([name, [start, length]]) => {
    const song = lazy(() => load(name, { whole: [start, length, true] }));

    return [name, createChannel(song, 'whole', SONG_FADE)];
  });
  const loopChannels = Object.keys(LOOP_SPANS_MS).map((name) => [
    name,
    createChannel(loops, name, LOOP_FADE),
  ]);

  return {
    teller: createTeller({ load: (name) => load(name, STORY_SPANS_MS[name]) }),

    mute: (isMuted) => Howler.mute(isMuted),

    cue(name, volume) {
      cues.volume(volume, cues.play(name));
    },

    follow({ song, music, levels, effects }, dt) {
      songChannels.forEach(([name, channel]) => channel.follow(name === song ? music : 0, dt));
      loopChannels.forEach(([name, channel]) => channel.follow(levels[name] * effects, dt));
    },
  };
}
