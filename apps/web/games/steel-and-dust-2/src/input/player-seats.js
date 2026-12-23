const PHONE_INDEX = -1;

// a pad by its slot and name: a phone pad has no slot of its own, so its name tells it apart
export const padKey = (pad) => `${pad.index}:${pad.id}`;
export const phoneKey = (id) => padKey({ index: PHONE_INDEX, id });
export const isPhoneKey = (key) => !!key && key.startsWith(`${PHONE_INDEX}:`);

export const padWithKey = (pads, key) =>
  (key && pads.find((pad) => pad && padKey(pad) === key)) || null;

function seatOf({ player, partner }, key) {
  if (player === key) {
    return 1;
  }

  return partner?.key === key ? 2 : 0;
}

// the pad that opened the players screen is Player 1's, so its START starts the run; opened by the
// keys or the mouse, a gamepad is free to join as Player 2, but a phone stays who it said
function openedBy({ player, partner }, key) {
  if (key && key !== partner?.key) {
    return key;
  }

  return isPhoneKey(player) ? player : null;
}

// who holds which pad. `player` is the pad Player 1 took, or null: the keys, the screen and any pad
// nobody took play Player 1 all the same. `partner` is what Player 2 plays with, a pad or the
// arrow-key half of the keyboard, or null for a run for one. `showing` is the player whose box shows the
// code, 0 for none: the next phone in is that player. `onChange` hears a seat change hands
export function createPlayerSeats() {
  const seats = { player: null, partner: null, showing: 0, picking: null, lastPad: null };
  seats.onChange = () => {};

  function put(changes) {
    Object.assign(seats, changes);
    seats.onChange();
  }

  const codeAfter = (taken) => (seats.showing === taken ? 0 : seats.showing);

  function takePlayer(key) {
    const partner = seats.partner?.key === key ? null : seats.partner;
    put({ player: key, partner, showing: codeAfter(1) });
  }

  function takePartner(device) {
    const player = seats.player === device.key ? null : seats.player;
    put({ partner: device, player, showing: codeAfter(2) });
  }

  function phoneAsks(id, number) {
    if (number === 1) {
      takePlayer(phoneKey(id));
    } else if (number === 2) {
      takePartner({ kind: 'pad', key: phoneKey(id) });
    }
  }

  return Object.assign(seats, {
    put,
    takePartner,
    phoneAsks,
    clearPlayer: () => put({ player: null }),
    clearPartner: () => put({ partner: null }),
    showCode: (number) => put({ showing: number }),
    phoneJoined: (id) => phoneAsks(id, seats.showing),
    openedBy: (key) => put({ player: openedBy(seats, key), showing: 0 }),
    seatOfPhone: (id) => seatOf(seats, phoneKey(id)),
    usesKeys: () => seats.partner?.kind === 'keys',
  });
}
