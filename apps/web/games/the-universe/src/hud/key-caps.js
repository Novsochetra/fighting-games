import { capOf } from '../data/cap-names.js';
import { KEY_GUIDE } from '../data/keys.js';

const STRIP_LENGTH = 6;

function capElement(document, code) {
  const cap = document.createElement('kbd');
  cap.textContent = capOf(code);
  cap.dataset.code = code;

  return cap;
}

export function capElements(document, { codes, isRange }) {
  const caps = codes.map((code) => capElement(document, code));

  return isRange ? [caps[0], '-', caps[1]] : caps;
}

export const hintsFor = (situation) =>
  (KEY_GUIDE.find(({ id }) => id === situation)?.keys ?? []).slice(0, STRIP_LENGTH);

export function pressCaps(document, code, isDown) {
  document
    .querySelectorAll(`kbd[data-code="${code}"]`)
    .forEach((cap) => cap.classList.toggle('down', isDown));
}
