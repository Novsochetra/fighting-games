const held = (keys, ...codes) => Number(codes.some((code) => keys.has(code)));

export const helmOf = ({ keys, stick }) => ({
  turn: held(keys, 'KeyD') - held(keys, 'KeyA') + stick.x,
  nose: held(keys, 'KeyE') - held(keys, 'KeyX'),
  gas: held(keys, 'KeyW') - held(keys, 'KeyS') - stick.y,
  isBoosted: Boolean(held(keys, 'ShiftLeft', 'ShiftRight')),
});
