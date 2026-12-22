import { SOUNDS } from '../data/sounds.js';
import { createEngineVoice } from './engine-voice.js';
import { createMusic } from './music.js';
import { openRig } from './rig.js';
import { Synth } from './synth.js';

const GAP_SECONDS = 0.045;
const LOUDEST = { effects: 0.85, music: 0.55 };

function buildDesk(window) {
  const rig = openRig(window);
  if (!rig) {
    return null;
  }

  const effects = new Synth(rig, rig.effects);

  return {
    rig,
    effects,
    engine: createEngineVoice(effects),
    music: createMusic(new Synth(rig, rig.music)),
  };
}

function strike(synth, sound, { volume, delay }) {
  for (const { make, ...voice } of SOUNDS[sound]) {
    synth[make]({ ...voice, volume: voice.volume * volume, delay: (voice.delay ?? 0) + delay });
  }
}

// Nothing is made until the player's first tap or key: browsers keep a page silent before that.
export function createAudio(window, levels) {
  const lastPlayed = new Map();
  let desk = null;

  const isRunning = () => desk?.rig.context.state === 'running';

  const applyLevels = () => {
    for (const name of desk ? ['effects', 'music'] : []) {
      const { gain } = desk.rig[name];
      const share = levels()[name];
      gain.setTargetAtTime(share * share * LOUDEST[name], desk.rig.context.currentTime, 0.06);
    }
  };

  return {
    applyLevels,

    unlock: () => {
      desk ??= buildDesk(window);
      desk?.rig.context.resume();
      applyLevels();
    },

    suspend: () => desk?.rig.context.suspend(),
    resume: () => desk?.rig.context.resume(),

    play: (sound, { volume = 1, delay = 0 } = {}) => {
      if (!isRunning() || volume < 0.02) {
        return;
      }

      const now = desk.rig.context.currentTime;
      if (now - (lastPlayed.get(sound) ?? -1) > GAP_SECONDS) {
        lastPlayed.set(sound, now);
        strike(desk.effects, sound, { volume, delay });
      }
    },

    follow: (jet, place) => isRunning() && desk.engine.follow(jet, place),
    hush: () => isRunning() && desk.engine.silence(),

    tune: (name) => {
      if (isRunning()) {
        desk.music.play(name);
        desk.music.update();
      }
    },
  };
}
