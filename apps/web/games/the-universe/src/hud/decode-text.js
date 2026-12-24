const LETTERS = 'ABCDEFGHJKLMNPRSTUVXYZ0123456789';
const SECONDS_A_LETTER = 0.035;
const LONGEST = 0.7;

const noise = (index, step) => LETTERS[(index * 7 + step * 13) % LETTERS.length];

export function decoded(text, progress, step) {
  const known = Math.floor(text.length * progress);

  return [...text]
    .map((letter, index) => (index < known || letter === ' ' ? letter : noise(index, step)))
    .join('');
}

export function createDecoder(element, { isStill }) {
  let target = '';
  let age = 0;

  return (text, dt) => {
    if (text !== target) {
      target = text;
      age = 0;
      element.setAttribute('aria-label', text);
    }

    age += dt;
    const length = Math.min(LONGEST, text.length * SECONDS_A_LETTER);
    const progress = isStill() ? 1 : Math.min(1, age / length);
    const shown = decoded(text, progress, Math.floor(age * 24));

    if (element.textContent !== shown) {
      element.textContent = shown;
    }
  };
}
