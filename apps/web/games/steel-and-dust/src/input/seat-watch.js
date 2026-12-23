import { isDown } from '../../../../packages/input/src/gamepad.js';
import { padKey, padWithKey } from './player-seats.js';

const START = 9;

function letGoOfLostPads(seats, pads) {
  const { player, partner } = seats;
  const playerGone = player && !padWithKey(pads, player);
  const partnerGone = partner?.key && !padWithKey(pads, partner.key);

  if (playerGone || partnerGone) {
    seats.put({ player: playerGone ? null : player, partner: partnerGone ? null : partner });
  }
}

// the pads while the players screen is open (`waiting`): the first START on a pad that is not
// Player 1's takes the empty second seat, and a pad put away gives its seat up
export function createSeatWatch(seats) {
  const startHeld = new Map();

  // a START already held as the screen opened takes no seat: it was pressed for something else
  function pressedStart(pad) {
    const key = padKey(pad);
    const down = isDown(pad, START);
    const pressed = down && startHeld.get(key) === false;
    startHeld.set(key, down);

    return pressed;
  }

  return function watch(pads, waiting) {
    if (!waiting) {
      startHeld.clear();
      return;
    }

    letGoOfLostPads(seats, pads);

    const standard = pads.filter((pad) => pad?.connected && pad.mapping === 'standard');
    const joining = standard.filter(pressedStart).find((pad) => padKey(pad) !== seats.player);
    if (joining && !seats.partner) {
      seats.takePartner({ kind: 'pad', key: padKey(joining) });
    }
  };
}
