import { canOpenCamera } from '../../../../../packages/qr-scan/src/camera.js';
import { openQrScan } from '../../../../../packages/qr-scan/src/qr-scan.js';
import { SCAN_WORDS } from '../../pad/pad-words.js';
import { codeOfScan } from '../../pad/room-code.js';

// a phone scans the computer's QR code in the game itself, and joins the room it names, as the
// camera app would open the link in the browser, out of the game on the home screen
export function createPhoneScan({ window, join }) {
  const gamePath = window.location.pathname;
  let scan = null;

  return {
    canScan: () => canOpenCamera(window.navigator),

    open(say) {
      say('');
      scan = openQrScan({
        window,
        host: window.document.body,
        words: SCAN_WORDS,
        handlers: {
          accept: (text) => codeOfScan(text, gamePath),
          onFound: join,
          onClose: (reason) => say(SCAN_WORDS.closed[reason]),
        },
      });
    },

    close: () => scan?.close(),
  };
}
