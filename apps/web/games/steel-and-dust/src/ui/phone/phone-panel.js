import { renderPairView } from '../../../../../packages/phone-pad/src/pair-view.js';
import { PAIR_WORDS } from '../../pad/pad-words.js';

// Phone pad: the room opens the first time the panel does, and stays open as the player leaves the
// panel to play, so the phones in it go on being pads
export function createPhonePanel({ root, phones }) {
  const draw = (state) => renderPairView(root, state, PAIR_WORDS);

  return {
    build: () => draw(phones.open(draw)),
    leave: () => phones.stopListening(draw),
  };
}
