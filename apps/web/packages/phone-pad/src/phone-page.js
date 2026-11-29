import { installTouchPad } from '../../touch-pad/src/install-touch-pad.js';
import { renderPad } from '../../touch-pad/src/pad-markup.js';
import { placePad, placesOf } from '../../touch-pad/src/pad-place.js';
import { installPadStyles } from '../../touch-pad/src/pad-styles.js';
import { installGestureGuards } from '../../screen/src/gesture-guards.js';
import { isButtonName } from './buttons.js';
import { liveUrlFor } from './phone-host.js';
import { startPhonePad } from './pad-phone.js';

const orientationOf = (window) =>
  window.innerWidth >= window.innerHeight ? 'landscape' : 'portrait';

function drawPad(window, layer, skin) {
  const layout = skin.layouts[orientationOf(window)];
  renderPad(layer, layout);
  placePad(layer, placesOf(layout), { fromSkin: true });
}

// a phone skin's inputs name buttons of the standard pad (buttons.js), so the game hears the phone
// as it hears any pad, and maps its buttons to its moves as it does for one
function handlerFor(pad) {
  const hold = (input, on) => isButtonName(input) && pad.set(input, on);

  return {
    press: (input) => hold(input, true),
    release: (input) => hold(input, false),
    steer: hold,
  };
}

// a phone stays lit while it is the pad, and lets go of what it holds as it is put away, or the
// game would see a button held until the phone came back
function installPageWatch(window, pad) {
  const { document, navigator } = window;
  const keepLit = () => navigator.wakeLock?.request('screen').catch(() => {});

  keepLit();
  document.addEventListener('visibilitychange', () => {
    if (document.hidden) {
      pad.releaseAll();
    } else {
      keepLit();
    }
  });
}

export const codeOf = (location) => new URL(location.href).searchParams.get('code') ?? '';

// the pad page: `layer` is where the skin's controls stand, `onChange` hears the phone's state
export function installPhonePage({ window, layer, skin, game, productionUrl, onChange }) {
  installPadStyles(window.document);

  const pad = startPhonePad({
    liveUrl: liveUrlFor(window.location, productionUrl),
    game,
    code: codeOf(window.location),
    WebSocket: window.WebSocket,
    RTCPeerConnection: window.RTCPeerConnection,
    onChange,
  });

  installTouchPad(layer, {
    handler: handlerFor(pad),
    stickMode: () => 'fixed',
    stickRest: () => null,
  });

  drawPad(window, layer, skin);
  window.addEventListener('resize', () => drawPad(window, layer, skin));

  // quick presses are double taps to Safari, which zooms on them and selects the labels
  installGestureGuards({
    window,
    document: window.document,
    root: window.document.body,
    surfaces: [layer],
  });

  installPageWatch(window, pad);

  return pad;
}
