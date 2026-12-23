import { joinForm } from './join-form.js';
import { createPhoneScan } from './phone-scan.js';

// Join a game: this device leaves its own game to be the pad of one on another screen
export function createJoinPanel({ root, joinPad }) {
  const { ownerDocument: document } = root;
  const scanner = createPhoneScan({ window: document.defaultView, join: joinPad });

  return {
    build() {
      const scan = scanner.canScan() ? scanner.open : null;
      root.replaceChildren(joinForm(document, { join: joinPad, scan }));
    },

    leave: () => scanner.close(),
  };
}
