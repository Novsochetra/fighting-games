import { readJson, writeJson } from '../../../../packages/host/src/json-storage.js';
import { MOMENT_CUES, START_SOUND } from '../data/sounds.js';
import { isWatching } from '../sim/dawn-story.js';
import { cuesBetween } from './cues.js';
import { createGearbox, engineLevels, engineRates } from './engine.js';
import { loopLevels, songFor } from './mix.js';

const SAVE_KEY = 'the-universe-sound';
const LIMB_CUES = /^(step|stroke)/;

function followStory(teller, { mode, isStory, isPlaying }, settings, dt) {
  if (!isWatching(mode)) {
    teller.hush();
  }

  teller.follow({ ...settings, isPaused: isStory && !isPlaying }, dt);
  if (!isStory) {
    teller.close();
  }
}

function followPlace(player, scene, { music, effects }, dt) {
  const levels = { ...loopLevels(scene), ...engineLevels(scene) };

  player.follow({ song: songFor(scene), music, levels, rates: engineRates(scene), effects }, dt);
}

export function createSound({ player, storage }) {
  const { teller } = player;
  const settings = { ...START_SOUND, ...readJson(storage, SAVE_KEY, {}) };
  const state = { before: null, isAway: false };
  const gearbox = createGearbox();

  const applyMute = () => player.mute(!settings.isOn || state.isAway);
  const cue = (name) => {
    if (settings.isOn) {
      player.cue(name, settings.effects * (LIMB_CUES.test(name) ? 0.45 : 0.8));
    }
  };

  applyMute();
  teller.open();

  return {
    cue,
    tell: teller.tell,
    hush: teller.hush,
    settings: () => ({ ...settings }),

    set(changes) {
      Object.assign(settings, changes);
      writeJson(storage, SAVE_KEY, settings);
      applyMute();
    },

    away(isAway) {
      state.isAway = isAway;
      applyMute();
      if (isAway) {
        teller.pause(true);
      }
    },

    moment: (kind) => teller.isSpeaking() || cue(MOMENT_CUES[kind] ?? 'note'),

    hear(scene, dt) {
      [...cuesBetween(state.before ?? scene, scene), ...gearbox.shift(scene, dt)].forEach(cue);
      state.before = scene;

      followStory(teller, scene, settings, dt);
      followPlace(player, scene, settings, dt);
    },
  };
}
