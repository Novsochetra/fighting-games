// what the pad page and the game's Phone pad panel say, from the live service's words
// (apps/live/src/pads/pad-sessions.js) and the way a phone's presses go
const CLOSED = {
  'no-room': 'No game has that code. Check it on the computer',
  full: 'Four phones are in already',
  'slow-down': 'Too many presses at once. Join again',
  closed: 'The game closed its room',
};

export const closedWords = (reason) => CLOSED[reason] ?? 'Lost the game. Check your connection';

const WAY_WORDS = { direct: 'on Wi-Fi, direct', relay: 'over the internet' };

const lagWords = (lag) => (lag ? ` · ${lag.usual} ms, up to ${lag.worst} ms` : '');

export const phoneWords = (slot, way, lag) => `Phone ${slot} · ${WAY_WORDS[way]}${lagWords(lag)}`;

export function phoneStatusWords(state) {
  if (state.status === 'closed') {
    return closedWords(state.reason);
  }

  return state.status === 'playing' ? `Player ${state.slot} · ${WAY_WORDS[state.way]}` : 'Joining…';
}

export const PAIR_WORDS = {
  opening: 'Opening a room for phones…',
  scan: 'Scan this with your phone’s camera',
  qrAlt: 'QR code of the phone pad link',
  typeCode: 'Room code',
  none: 'No phone yet',
  phone: phoneWords,
  closed: (reason) => `${closedWords(reason)}. Open this again to try again`,
};

export const JOIN_WORDS = {
  ask: 'Type the code the computer shows',
  label: 'Room code',
  join: 'Be the pad',
  showCode: 'Show a code here instead',
};
