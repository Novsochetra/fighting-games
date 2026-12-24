import { readJson, writeJson } from '../../../../packages/host/src/json-storage.js';
import { MOMENT_CUES, START_SOUND } from '../data/sounds.js';
import { cuesBetween } from './cues.js';
import { loopLevels, songFor } from './mix.js';

const SAVE_KEY = 'from-nothing-sound';
const LIMB_CUES = /^(step|stroke)/;

export function createSound({ player, storage }) {
  const settings = { ...START_SOUND, ...readJson(storage, SAVE_KEY, {}) };
  const state = { before: null, isAway: false };

  const applyMute = () => player.mute(!settings.isOn || state.isAway);
  const cue = (name) => {
    if (settings.isOn) {
      player.cue(name, settings.effects * (LIMB_CUES.test(name) ? 0.45 : 0.8));
    }
  };

  applyMute();

  return {
    cue,

    get settings() {
      return { ...settings };
    },

    set(changes) {
      Object.assign(settings, changes);
      writeJson(storage, SAVE_KEY, settings);
      applyMute();
    },

    away(isAway) {
      state.isAway = isAway;
      applyMute();
    },

    moment: (kind) => cue(MOMENT_CUES[kind] ?? 'note'),

    hear(scene, dt) {
      if (state.before) {
        cuesBetween(state.before, scene).forEach(cue);
      }

      state.before = scene;
      const { music, effects } = settings;
      player.follow({ song: songFor(scene), music, levels: loopLevels(scene), effects }, dt);
    },
  };
}
