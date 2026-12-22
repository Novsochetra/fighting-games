import { JOIN_WORDS, SCAN_WORDS } from '../../pad/pad-words.js';
import { isRoomCode, tidyCode } from '../../pad/room-code.js';

function element(document, tag, className, text) {
  const node = document.createElement(tag);
  node.className = className;
  node.textContent = text ?? '';

  return node;
}

function button(document, className, text) {
  const node = element(document, 'button', `mbtn ${className}`, text);
  node.type = 'button';

  return node;
}

function codeInput(document) {
  const input = element(document, 'input', 'phone-join-code');
  Object.assign(input, { name: 'code', maxLength: 8, autocomplete: 'off', spellcheck: false });
  input.setAttribute('autocapitalize', 'characters');
  input.setAttribute('aria-label', JOIN_WORDS.label);

  return input;
}

// the camera opens over the game, and what it says when it closes without a code (the camera off,
// none there) shows under the button
function scanParts(document, scan) {
  const note = element(document, 'p', 'phone-join-note');
  note.setAttribute('role', 'status');

  const open = button(document, 'primary phone-join-scan', SCAN_WORDS.open);
  open.addEventListener('click', () => scan((said) => (note.textContent = said)));

  return [open, note];
}

// iPhone opens a scanned link in Safari, never in the game on the home screen, so on a phone the
// panel scans the computer's QR code itself where it has a camera (`scan`), or lets the player type
// the code, and they stay in the game they opened
export function joinForm(document, { join, showRoom, scan }) {
  const form = element(document, 'form', 'phone-join');
  const input = codeInput(document);

  const submit = element(document, 'button', 'mbtn phone-join-go', JOIN_WORDS.join);
  submit.type = 'submit';
  submit.classList.toggle('primary', !scan);

  const instead = button(document, 'phone-join-instead', JOIN_WORDS.showCode);

  form.addEventListener('submit', (event) => {
    event.preventDefault();
    const code = tidyCode(input.value);
    input.classList.toggle('is-wrong', !isRoomCode(code));
    if (isRoomCode(code)) {
      join(code);
    }
  });
  instead.addEventListener('click', showRoom);

  const ask = element(document, 'p', 'phone-join-ask', scan ? JOIN_WORDS.orType : JOIN_WORDS.ask);
  form.append(...(scan ? scanParts(document, scan) : []), ask, input, submit, instead);

  return form;
}
