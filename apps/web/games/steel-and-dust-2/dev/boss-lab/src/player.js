import { TICK_MS } from '../../../src/config.js';

export const SPEEDS = [1, 0.5, 0.25, 0.1];

// shows the frames one after another by the screen's own clock, and says of each that it is `next`; at the end it stops
export function createPlayer(win, { next, onStop }) {
  const clock = { isOn: false, speed: 1, last: null, due: 0 };

  async function frame(now) {
    if (!clock.isOn) {
      return;
    }

    clock.due += ((now - (clock.last ?? now)) * clock.speed) / TICK_MS;
    clock.last = now;
    const steps = Math.floor(clock.due);
    clock.due -= steps;
    if (steps > 0 && !(await next(steps))) {
      stop();
      return;
    }

    win.requestAnimationFrame(frame);
  }

  function start() {
    Object.assign(clock, { isOn: true, last: null, due: 0 });
    win.requestAnimationFrame(frame);
  }

  function stop() {
    clock.isOn = false;
    onStop();
  }

  return { clock, start, stop };
}
