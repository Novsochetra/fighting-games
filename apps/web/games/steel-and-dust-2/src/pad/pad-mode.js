import { liveUrlFor } from '../../../../packages/host/src/live-url.js';
import { padCodeOf, startPhonePad } from '../../../../packages/phone-pad/src/pad-phone.js';
import { GAME_ID } from '../online/board-api.js';
import { LIVE_SERVICE_URL } from '../online/live-service.js';

const PAD_MODES = new Set(['pad', 'padMenu', 'padSeat']);

export const isPadMode = (game) => PAD_MODES.has(game.mode);

const needsSeat = ({ status, seat }) => status === 'playing' && seat === 0;

function followSeat(game, was, now) {
  if (needsSeat(now) && !needsSeat(was)) {
    game.mode = 'padSeat';
  } else if (needsSeat(was) && !needsSeat(now) && game.mode === 'padSeat') {
    game.mode = 'pad';
  }
}

// the game opened by another's QR code (`?code=`) is that game's pad: it runs no fight of its own,
// only its touch controls, in the player's own skin and layout, which go to the game the code names
export function startPadMode({ window, game }) {
  const code = padCodeOf(window.location);
  if (!code) {
    return null;
  }

  const listeners = new Set();
  let state = { status: 'joining', slot: 0, seat: null, way: 'relay', reason: '' };
  const pad = startPhonePad({
    liveUrl: liveUrlFor(window.location, LIVE_SERVICE_URL),
    game: GAME_ID,
    code,
    WebSocket: window.WebSocket,
    RTCPeerConnection: window.RTCPeerConnection,

    onChange: (next) => {
      followSeat(game, state, next);
      state = { ...next };
      listeners.forEach((listener) => listener(state));
    },
  });

  game.mode = 'pad';
  game.device.touchUsed = true;

  return {
    pad,

    beSeat(seat) {
      pad.askSeat(seat);
      game.mode = 'pad';
    },

    listen(listener) {
      listeners.add(listener);
      listener(state);
    },
  };
}
