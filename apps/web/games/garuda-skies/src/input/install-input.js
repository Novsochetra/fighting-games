import { installKeys } from './keys.js';
import { installFingers, installMouse } from './pointer.js';

const LEFT_BUTTON = 0;
const RIGHT_BUTTON = 2;

const flyingMouse = ({ window, controls }) => ({
  move: (event) => {
    controls.mouse.point(event, window);
    controls.steer('mouse');
  },

  press: ({ button }) => {
    if (button === RIGHT_BUTTON) {
      controls.act('fire', 'mouse');
    } else if (button === LEFT_BUTTON) {
      controls.mouse.press();
    }
  },

  release: ({ button }) => {
    if (button === LEFT_BUTTON && controls.mouse.release()) {
      controls.act('roll', 'mouse');
    }
  },
});

const flyingFinger = ({ window, controls, wakeTouch }) => ({
  press: (event) => {
    controls.device = 'touch';
    wakeTouch();
    controls.glance.press(event);
  },

  move: (event) => controls.glance.move(event, window),
  release: (event) => controls.glance.release(event),
  leave: (event) => controls.glance.release(event),
});

const pointing = ({ controls, stage, device }) =>
  Object.fromEntries(
    ['move', 'press', 'release'].map((type) => [
      type,
      (event) => {
        controls.device = device;
        controls.events.push({ type, finger: device === 'touch', ...stage.toCard(event) });
      },
    ]),
  );

const byMode = (isFlying, inFlight, inMenus) =>
  Object.fromEntries(
    ['move', 'press', 'release', 'leave'].map((type) => [
      type,
      (event) => (isFlying() ? inFlight[type] : inMenus[type])?.(event),
    ]),
  );

export function installInput({ window, document, surface, controls, stage, isFlying, wakeTouch }) {
  const leave = () => controls.letGo();
  const mouse = flyingMouse({ window, controls });
  const finger = flyingFinger({ window, controls, wakeTouch });
  const inMenus = (device) => ({ ...pointing({ controls, stage, device }), leave });

  installMouse({
    window,
    document,
    surface,
    hears: byMode(isFlying, { ...mouse, leave }, inMenus('mouse')),
  });
  installFingers({ surface, hears: byMode(isFlying, finger, inMenus('touch')) });

  installKeys(window, {
    press: (event) => {
      controls.keyDown(event, isFlying());

      return event.code.startsWith('Arrow') || event.code === 'Space';
    },

    release: (event) => controls.keyUp(event),
  });

  window.addEventListener('blur', leave);
}
