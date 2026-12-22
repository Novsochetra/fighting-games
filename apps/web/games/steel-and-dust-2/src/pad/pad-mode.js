import { padCodeOf, startPhonePad } from '../../../../packages/phone-pad/src/pad-phone.js';
import { liveUrlFor } from '../../../../packages/phone-pad/src/phone-host.js';
import { GAME_ID } from '../online/board-api.js';
import { LIVE_SERVICE_URL } from '../online/live-service.js';

const PAD_MODES = new Set(['pad', 'padMenu']);

export const isPadMode = (game) => PAD_MODES.has(game.mode);

// the game opened by another's QR code (`?code=`) is that game's pad: it runs no fight of its own,
// only its touch controls, in the player's own skin and layout, which go to the game the code names
export function startPadMode({ window, game }) {
  const code = padCodeOf(window.location);
  if (!code) {
    return null;
  }

  const listeners = new Set();
  let state = { status: 'joining', slot: 0, way: 'relay', reason: '' };
  const pad = startPhonePad({
    liveUrl: liveUrlFor(window.location, LIVE_SERVICE_URL),
    game: GAME_ID,
    code,
    WebSocket: window.WebSocket,
    RTCPeerConnection: window.RTCPeerConnection,

    onChange: (next) => {
      state = { ...next };
      listeners.forEach((listener) => listener(state));
    },
  });

  game.mode = 'pad';
  game.device.touchUsed = true;

  return {
    pad,

    listen(listener) {
      listeners.add(listener);
      listener(state);
    },
  };
}
