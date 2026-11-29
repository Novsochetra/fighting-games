import { renderPairView } from '../../../../../packages/phone-pad/src/pair-view.js';
import { PAIR_WORDS } from '../../pad/pad-words.js';
import { joinForm } from './join-form.js';

// Phone as pad: on a computer the room opens the first time the panel does, and stays open as the
// player leaves the panel to play, so the phones in it go on being pads. On a phone it first asks
// for the code of a room to join, as this phone is more likely the pad than the game
export function createPhonePanel({ root, phones, game, exits }) {
  const draw = (state) => renderPairView(root, state, PAIR_WORDS);
  const showRoom = () => draw(phones.open(draw));

  return {
    build() {
      if (game.device.coarsePointer) {
        root.replaceChildren(joinForm(root.ownerDocument, { join: exits.joinPad, showRoom }));
      } else {
        showRoom();
      }
    },

    leave: () => phones.stopListening(draw),
  };
}
