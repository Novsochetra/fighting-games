import { renderPairView } from '../../../../../packages/phone-pad/src/pair-view.js';
import { PAIR_WORDS } from '../../pad/pad-words.js';

// Connect a phone: the room opens the first time a panel asks, and stays open as the player leaves
// the panel to play, so the phones in it go on being pads. Any device can be the screen, a phone
// or a foldable too, so none is asked what it is
export function createPhonePanel({ root, phones }) {
  const draw = (state) => renderPairView(root, state, PAIR_WORDS);

  return {
    build: () => draw(phones.open(draw)),
    leave: () => phones.stopListening(draw),
  };
}
