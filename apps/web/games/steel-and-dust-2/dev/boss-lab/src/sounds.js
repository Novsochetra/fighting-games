import { createAudio } from '../../../src/audio/index.js';
import { newGame } from './fight/meet-boss.js';

// the game's own sounds, with no music, heard in the middle whatever side of the court they came from
export function createSounds() {
  const game = newGame('moss');
  game.settings.music = 0;
  const audio = createAudio(game);

  return {
    allow: audio.unlock,

    play: (sounds) => {
      for (const { key, big, options } of sounds) {
        audio.sfx(key, big, { ...options, x: undefined });
      }
    },
  };
}
