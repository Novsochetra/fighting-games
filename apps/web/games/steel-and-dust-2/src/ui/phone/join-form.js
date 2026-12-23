import { JOIN_WORDS, SCAN_WORDS } from '../../pad/pad-words.js';
import { isRoomCode, tidyCode } from '../../pad/room-code.js';

function element(document, tag, className, text) {
  const node = document.createElement(tag);
  node.className = className;
  node.textContent = text ?? '';

  return node;
}

function codeInput(document) {
  const input = element(document, 'input', 'stone-slot phone-join-code');
  Object.assign(input, { name: 'code', maxLength: 8, autocomplete: 'off', spellcheck: false });
  input.setAttribute('autocapitalize', 'characters');
  input.setAttribute('aria-label', JOIN_WORDS.label);

  return input;
}

function noteLine(document) {
  const note = element(document, 'p', 'phone-join-note');
  note.setAttribute('role', 'status');

  return note;
}

function scanButton(document, scan, say) {
  const open = element(document, 'button', 'mbtn primary phone-join-scan', SCAN_WORDS.open);
  open.type = 'button';
  open.addEventListener('click', () => scan(say));

  const list = element(document, 'div', 'mlist');
  list.append(open);

  return list;
}

function codeRow(document, input) {
  const submit = element(document, 'button', 'stone-btn phone-join-go', JOIN_WORDS.join);
  submit.type = 'submit';

  const row = element(document, 'div', 'phone-join-row');
  row.append(input, submit);

  return row;
}

// iPhone opens a scanned link in Safari, never in the game on the home screen, so on a phone the
// panel scans the computer's QR code itself where it has a camera (`scan`), or lets the player type
// the code, and they stay in the game they opened
export function joinForm(document, { join, scan }) {
  const form = element(document, 'form', 'phone-join');
  const input = codeInput(document);
  const note = noteLine(document);
  const say = (said) => (note.textContent = said);

  form.addEventListener('submit', (event) => {
    event.preventDefault();
    const code = tidyCode(input.value);
    const right = isRoomCode(code);

    input.classList.toggle('is-wrong', !right);
    say(right ? '' : JOIN_WORDS.wrong);
    if (right) {
      join(code);
    }
  });

  form.append(
    element(document, 'p', 'phone-join-how', JOIN_WORDS.how),
    ...(scan ? [scanButton(document, scan, say)] : []),
    element(document, 'p', 'phone-join-ask', scan ? JOIN_WORDS.orType : JOIN_WORDS.ask),
    codeRow(document, input),
    note,
  );

  return form;
}
