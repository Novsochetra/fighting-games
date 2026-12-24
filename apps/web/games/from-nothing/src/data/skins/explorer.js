const STEER = { up: 'up', right: 'right', down: 'down', left: 'left' };

const key = (id, label, at) => ({
  id,
  kind: 'button',
  inputs: [id],
  label,
  class: 'pad-key',
  at,
  size: 68,
});

// The bar of time lies along the bottom, so every control stands above it; held wide, the keys also
// keep left of the camera's buttons.
const itemsWith = ({ stick, keys: { dx, dy } }) => [
  { id: 'stick', kind: 'stick', inputs: STEER, class: 'pad-lever', at: stick, size: 120 },
  key('rise', 'Up', { x: 1, y: 1, dx, dy: dy - 78 }),
  key('sink', 'Down', { x: 1, y: 1, dx: dx - 78, dy: dy - 78 }),
  key('fly', 'Fly', { x: 1, y: 1, dx, dy }),
];

export const EXPLORER = {
  id: 'explorer',
  name: 'Explorer',
  about: 'A stick on the left; up, down and fly on the right',
  layouts: {
    landscape: { items: itemsWith({ stick: { x: 0.12, y: 0.47 }, keys: { dx: -128, dy: -178 } }) },
    portrait: { items: itemsWith({ stick: { x: 0.22, y: 0.72 }, keys: { dx: -58, dy: -190 } }) },
  },
};
