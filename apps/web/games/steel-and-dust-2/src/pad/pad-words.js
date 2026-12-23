// what the pad page and the game's Phone pad panel say, from the live service's words
// (apps/live/src/pads/pad-sessions.js) and the way a phone's presses go
const CLOSED = {
  'no-room': 'No game has that code. Check it on the big screen',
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

  if (state.status !== 'playing') {
    return 'Joining…';
  }

  const who = state.seat ? `Player ${state.seat}` : `Phone ${state.slot}`;

  return `${who} · ${WAY_WORDS[state.way]}`;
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

// a player's box on the players screen has room for less
export const SEAT_PAIR_WORDS = {
  ...PAIR_WORDS,
  opening: 'Getting a code…',
  scan: 'Scan with your phone',
  typeCode: 'Code',
  closed: () => 'No phones right now. Check your connection, then try again',
};

export const JOIN_WORDS = {
  how: 'On the big screen, open this game and press Play, then Use a phone.',
  ask: 'Type the code under it',
  orType: 'or type the code under it',
  label: 'Room code',
  join: 'Join',
  wrong: 'A code is 6 letters and numbers. Look at the big screen again',
};

export const SCAN_WORDS = {
  open: 'Scan QR code',
  title: 'Scan the QR code',
  hint: 'Point the camera at the QR code on the big screen',
  notThis: 'That QR code is not a Steel & Dust 2 room. Point at the one on the big screen',
  cancel: 'Cancel',
  closed: {
    cancelled: '',
    blocked: 'The camera is off for this game. Allow it in Settings, or type the code',
    'no-camera': 'No camera free to use. Type the code instead',
    failed: 'The camera did not start. Type the code instead',
  },
};
