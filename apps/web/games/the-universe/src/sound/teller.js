import { eased } from './mix.js';

const VOICE_FADE = 0.4;
const MUSIC_FADE = 1.8;

function createPart(howl, scene, fade) {
  const id = howl.play(scene);
  const state = { level: null, isLeaving: false, isPaused: false, isOver: false };
  howl.once('end', () => (state.isOver = true), id);

  return {
    leave: () => (state.isLeaving = true),

    pause(isPaused) {
      if (isPaused === state.isPaused) {
        return;
      }

      state.isPaused = isPaused;
      if (isPaused) {
        howl.pause(id);
      } else {
        howl.play(id);
      }
    },

    followWhileAlive(volume, dt) {
      if (state.isOver) {
        return false;
      }

      const target = state.isLeaving ? 0 : volume;
      const level = eased(state.level ?? target, target, dt, fade);
      if (level !== state.level) {
        howl.volume(level, id);
      }

      state.level = level;
      if (state.isLeaving && level === 0) {
        howl.stop(id);
        return false;
      }

      return true;
    },
  };
}

export function createTeller({ load }) {
  const files = {};
  let parts = { music: [], voice: [] };
  const all = () => [...parts.music, ...parts.voice];
  const file = (name) => (files[name] ??= load(name));
  const pause = (isPaused) => all().forEach((part) => part.pause(isPaused));

  return {
    pause,
    isSpeaking: () => parts.voice.length > 0,
    hush: () => all().forEach((part) => part.leave()),

    open() {
      file('scenes');
      file('narrator');
    },

    tell(scene, { isSpoken }) {
      parts.voice.forEach((part) => part.leave());
      parts.music.push(createPart(file('scenes'), scene, MUSIC_FADE));
      if (isSpoken) {
        parts.voice.push(createPart(file('narrator'), scene, VOICE_FADE));
      }
    },

    follow({ music, voice, isPaused }, dt) {
      pause(isPaused);
      parts = {
        music: parts.music.filter((part) => part.followWhileAlive(music, dt)),
        voice: parts.voice.filter((part) => part.followWhileAlive(voice, dt)),
      };
    },

    // the story is minutes of sound, too much for a phone to hold for the rest of the game
    close() {
      if (all().length > 0) {
        return;
      }

      for (const [name, howl] of Object.entries(files)) {
        howl.unload();
        delete files[name];
      }
    },
  };
}
