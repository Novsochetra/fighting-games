const WAIT_MS = 200;

// the game in the frame is the real one, at its own address; it hands its handle to the window
// once it has booted, and its play loop starts once the title's art is in
export function whenGameReady(frame) {
  return new Promise((resolve) => {
    const look = () => {
      const handle = frame.contentWindow?.__steelAndDust;
      if (handle && handle.game.mode === 'title') {
        resolve({ handle, win: frame.contentWindow });
        return;
      }

      setTimeout(look, WAIT_MS);
    };

    look();
  });
}
