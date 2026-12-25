const STEER = { up: 'up', right: 'right', down: 'down', left: 'left' };

const key = (id, label, { dx, dy, size }) => ({
  id,
  kind: 'button',
  inputs: [id],
  label,
  class: 'pad-key',
  at: { x: 1, y: 1, dx, dy },
  size,
});

// the strip of time lies along the bottom, so every control stands above it; the key a thumb needs
// most is the big one in the corner
const itemsWith = (stick) => [
  { id: 'stick', kind: 'stick', inputs: STEER, class: 'pad-lever', at: stick, size: 116 },
  key('rise', 'Up', { dx: -56, dy: -120, size: 80 }),
  key('boost', 'Boost', { dx: -56, dy: -120, size: 80 }),
  key('sink', 'Down', { dx: -138, dy: -104, size: 62 }),
  key('noseUp', 'Up', { dx: -50, dy: -204, size: 62 }),
  key('noseDown', 'Down', { dx: -138, dy: -104, size: 62 }),
  key('fly', 'Fly', { dx: -50, dy: -204, size: 62 }),
];

export const EXPLORER = {
  id: 'explorer',
  name: 'Explorer',
  about: 'A stick on the left; jump, fly, up and down on the right',
  layouts: {
    landscape: { items: itemsWith({ x: 0.12, y: 0.65 }) },
    portrait: { items: itemsWith({ x: 0.2, y: 0.8 }) },
  },
};
