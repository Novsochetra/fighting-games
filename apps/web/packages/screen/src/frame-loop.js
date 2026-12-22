export function startLoop(window, step, { longestFrameMs }) {
  let last = null;

  function frame(now) {
    const milliseconds = last === null ? 0 : Math.min(now - last, longestFrameMs);

    last = now;
    // asked for first, so a frame that throws costs that frame and not the game
    window.requestAnimationFrame(frame);
    step(milliseconds);
  }

  window.requestAnimationFrame(frame);
}
