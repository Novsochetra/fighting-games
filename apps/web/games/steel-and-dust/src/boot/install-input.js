import { installAudioUnlock } from '../audio/index.js';
import { createGamepadReader } from '../input/gamepad.js';
import { installKeyboard } from '../input/keyboard.js';
import { installGameTouchPad, installPauseButton } from '../input/touch-actions.js';
import { createPadTouchActions, installPadKeys } from '../pad/pad-touch.js';
import { installPadWatch } from '../pad/pad-watch.js';
import { pause } from '../sim/stage/flow.js';

function installPointerTracking(window, { game, audio, ui, layout }) {
  window.addEventListener(
    'pointerdown',
    (event) => {
      ui.noteInput(event.pointerType === 'touch' ? 'touch' : 'mouse');
      if (event.pointerType === 'touch' && !game.device.touchUsed) {
        game.device.touchUsed = true;
        layout.applyTouchSettings();
      }

      audio.unlock();
    },
    true,
  );
}

function installTouchControls({ window, elements, game, audio, layout, padMode }) {
  if (!padMode) {
    installPauseButton(elements.pauseButton, { game, audio });

    return installGameTouchPad({ elements, game, audio, layout });
  }

  installPadKeys(elements.padKeys, { pad: padMode.pad, audio });
  installPadWatch(window, padMode);
  const handler = createPadTouchActions({ pad: padMode.pad, game, audio });

  return installGameTouchPad({ elements, game, audio, layout, handler });
}

export function installInput(context) {
  const { window, elements, game, audio, ui, layout, menus, phones, seats } = context;

  installAudioUnlock(window, audio);
  installKeyboard(window, { game, audio, menus, ui, seats });
  installPointerTracking(window, { game, audio, ui, layout });
  window.document.addEventListener('visibilitychange', () => {
    if (window.document.hidden) {
      pause(game);
    }
  });
  elements.canvas.addEventListener('pointerdown', () =>
    elements.canvas.focus({ preventScroll: true }),
  );
  const touchPad = installTouchControls(context);
  const gamepad = createGamepadReader({ navigator: phones.navigator, game, menus, ui, seats });

  return { touchPad, gamepad };
}
