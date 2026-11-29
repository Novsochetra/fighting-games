import { JOIN_WORDS } from '../../pad/pad-words.js';

const CODE = /^[A-Z2-9]{6}$/;

// a code as a friend reads it out: any case, with spaces or a dash
export const tidyCode = (typed) => typed.toUpperCase().replace(/[\s-]/g, '');

function element(document, tag, className, text) {
  const node = document.createElement(tag);
  node.className = className;
  node.textContent = text ?? '';

  return node;
}

function codeInput(document) {
  const input = element(document, 'input', 'phone-join-code');
  Object.assign(input, { name: 'code', maxLength: 8, autocomplete: 'off', spellcheck: false });
  input.setAttribute('autocapitalize', 'characters');
  input.setAttribute('aria-label', JOIN_WORDS.label);

  return input;
}

// iPhone opens a scanned link in Safari, never in the game on the home screen, so on a phone the
// panel lets the player type the computer's code here instead, and stay in the game they opened
export function joinForm(document, { join, showRoom }) {
  const form = element(document, 'form', 'phone-join');
  const input = codeInput(document);
  const submit = element(document, 'button', 'mbtn primary phone-join-go', JOIN_WORDS.join);
  const instead = element(document, 'button', 'mbtn phone-join-instead', JOIN_WORDS.showCode);
  submit.type = 'submit';
  instead.type = 'button';

  form.addEventListener('submit', (event) => {
    event.preventDefault();
    const code = tidyCode(input.value);
    input.classList.toggle('is-wrong', !CODE.test(code));
    if (CODE.test(code)) {
      join(code);
    }
  });
  instead.addEventListener('click', showRoom);

  form.append(element(document, 'p', 'phone-join-ask', JOIN_WORDS.ask), input, submit, instead);

  return form;
}
