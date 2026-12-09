const KEYS = {
  ArrowLeft: 'left',
  KeyA: 'left',
  ArrowRight: 'right',
  KeyD: 'right',
  ArrowUp: 'jump',
  KeyW: 'jump',
  Space: 'jump',
};

export function installInput(window, { restart }) {
  const input = { left: false, right: false, jump: false };
  const press = (held) => (event) => {
    if (event.code === 'KeyR' && held) {
      restart();
    }

    if (KEYS[event.code]) {
      event.preventDefault();
      input[KEYS[event.code]] = held;
    }
  };

  window.addEventListener('keydown', press(true));
  window.addEventListener('keyup', press(false));

  return input;
}
