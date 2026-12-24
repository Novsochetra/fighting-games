export function installHoldButton(button, keys, code) {
  const letGo = () => keys.delete(code);

  button.addEventListener('pointerdown', (event) => {
    button.setPointerCapture?.(event.pointerId);
    keys.add(code);
  });

  for (const type of ['pointerup', 'pointercancel', 'lostpointercapture']) {
    button.addEventListener(type, letGo);
  }
}
