const PIXELS_A_SECOND = 460;
const EASE = 10;
const SETTLED = 1;

const LEFT = ['ArrowLeft', 'KeyQ'];
const RIGHT = ['ArrowRight', 'KeyR'];

export const LOOK_KEYS = [...LEFT, ...RIGHT, 'ArrowUp', 'ArrowDown'];

const held = (keys, codes) => Number(codes.some((code) => keys.has(code)));

export function createKeyLook() {
  const pace = { x: 0, y: 0 };

  const ease = (axis, wanted, dt) => {
    pace[axis] += (wanted * PIXELS_A_SECOND - pace[axis]) * (1 - Math.exp(-dt * EASE));
    if (!wanted && Math.abs(pace[axis]) < SETTLED) {
      pace[axis] = 0;
    }

    return pace[axis] * dt;
  };

  return (keys, dt) => ({
    x: ease('x', held(keys, RIGHT) - held(keys, LEFT), dt),
    y: ease('y', held(keys, ['ArrowDown']) - held(keys, ['ArrowUp']), dt),
  });
}
