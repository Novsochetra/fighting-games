const UP = ['Space', 'KeyE'];
const DOWN = ['KeyX'];

const isHeld = (keys, codes) => Number(codes.some((code) => keys.has(code)));

export const liftOf = (keys) => isHeld(keys, UP) - isHeld(keys, DOWN);
