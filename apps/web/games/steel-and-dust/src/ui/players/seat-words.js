import { isPhoneKey } from '../../input/player-seats.js';

const KEYS = { icon: 'keyboard', name: 'Keyboard' };
const SCREEN = { icon: 'screen', name: 'This screen' };
const NOBODY = { icon: 'none', name: 'Not playing' };
const CANCEL = { act: 'hideCode', label: 'Cancel' };

const padDevice = (key) =>
  isPhoneKey(key) ? { icon: 'phone', name: 'Phone' } : { icon: 'gamepad', name: 'Gamepad' };

function playerDevice({ player, partner }, isTouchScreen) {
  if (player) {
    return { ...padDevice(player), note: 'Ready' };
  }

  if (isTouchScreen) {
    return { ...SCREEN, note: 'Ready' };
  }

  return { ...KEYS, note: partner?.kind === 'keys' ? 'W A S D keys · Ready' : 'Ready' };
}

function partnerDevice({ partner }) {
  if (!partner) {
    return { ...NOBODY, note: 'A gamepad joins with START' };
  }

  return partner.kind === 'keys'
    ? { ...KEYS, note: 'Arrow keys · Ready' }
    : { ...padDevice(partner.key), note: 'Ready' };
}

function playerButton({ player, showing }) {
  if (showing === 1) {
    return CANCEL;
  }

  return isPhoneKey(player)
    ? { act: 'dropPlayer', label: 'Remove' }
    : { act: 'phone1', label: 'Use a phone' };
}

function partnerButton({ partner, showing }) {
  if (showing === 2) {
    return CANCEL;
  }

  return partner
    ? { act: 'dropPartner', label: 'Remove' }
    : { act: 'phone2', label: 'Use a phone' };
}

export function describeSeats(seats, isTouchScreen) {
  return {
    player: { ...playerDevice(seats, isTouchScreen), button: playerButton(seats) },
    partner: { ...partnerDevice(seats), button: partnerButton(seats) },
    count: seats.partner ? '2 players' : '1 player',
  };
}
