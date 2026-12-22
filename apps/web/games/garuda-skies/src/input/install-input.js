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
    ['move', 'press', 'release'].map((type) => [
      type,
      (event) => (isFlying() ? inFlight[type] : inMenus[type])?.(event),
    ]),
  );

export function installInput({ window, document, surface, controls, stage, isFlying }) {
  const letGo = () => controls.letGo();
  const mouseMenus = pointing({ controls, stage, device: 'mouse' });
  const fingerMenus = pointing({ controls, stage, device: 'touch' });

  installMouse({
    window,
    document,
    surface,
    hears: { ...byMode(isFlying, flyingMouse({ window, controls }), mouseMenus), leave: letGo },
  });
  installFingers({ surface, hears: { ...byMode(isFlying, {}, fingerMenus), leave: letGo } });

  installKeys(window, {
    press: (event) => {
      controls.keyDown(event, isFlying());

      return event.code.startsWith('Arrow') || event.code === 'Space';
    },

    release: (event) => controls.keyUp(event),
  });

  window.addEventListener('blur', letGo);
}
