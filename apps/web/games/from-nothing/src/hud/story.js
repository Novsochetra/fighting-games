const OPENING_SILENCE = 7.5;

export function createStory({ narration, soundNow }) {
  let silence = 0;

  return {
    hideWords: narration.hide,
    isSilent: () => silence > 0,

    open() {
      silence = OPENING_SILENCE;
    },

    wait(dt) {
      silence -= dt;
    },

    leave() {
      silence = 0;
      narration.hide();
      soundNow()?.hush();
    },

    tell({ scene, title, text }, { names, isPlaying, isSpoken }) {
      narration.show(title(names), text);

      if (isPlaying) {
        soundNow()?.tell(scene, { isSpoken });
      }
    },
  };
}
