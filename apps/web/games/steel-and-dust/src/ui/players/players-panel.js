import { renderPairView } from '../../../../../packages/phone-pad/src/pair-view.js';
import { SEAT_PAIR_WORDS } from '../../pad/pad-words.js';
import { playersItems } from '../menus/menu-items.js';
import { drawSeats, seatButton, seatCard } from './seat-cards.js';

// Who plays?: a box for each player, whose Use a phone shows the QR code in it, so the phone that
// scans it is that player. One box shows the code at a time. The room for phones opens with the first
// code and stays open as the run starts, so they go on being pads. Every device offers it, as a phone,
// a foldable or a tablet can be the screen others play on; one with a touch screen can be another
// game's pad instead
export function createPlayersPanel({ root, game, ui, seats, phones }) {
  const startButton = root.querySelector('[data-act="startPlayers"]');
  const openCard = () => seatCard(root, seats.showing);

  function drawRoom(state) {
    if (seats.showing) {
      renderPairView(openCard().querySelector('.phone-pair'), state, SEAT_PAIR_WORDS);
    }
  }

  return {
    firstSelected: () => playersItems(root).indexOf(startButton),
    nextStep: () => (seats.showing ? seatButton(openCard()) : startButton),

    build() {
      seats.openedBy(ui.lastInput === 'pad' ? seats.lastPad : null);
    },

    refresh() {
      drawSeats(root, seats, game.device.coarsePointer);
      if (seats.showing) {
        drawRoom(phones.open(drawRoom));
      }
    },

    backOut() {
      const wasShowing = !!seats.showing;
      if (wasShowing) {
        seats.showCode(0);
      }

      return wasShowing;
    },

    leave() {
      seats.showing = 0;
      phones.stopListening(drawRoom);
    },
  };
}
