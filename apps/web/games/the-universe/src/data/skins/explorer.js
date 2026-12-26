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
// most is the big one in the corner. A phone held sideways has buttons right above that corner, and
// the list of worlds in the ship, so there the big key stands lower and the others further in
const itemsWith = ({ stick, big, fly, noseUp }) => [
  { id: 'stick', kind: 'stick', inputs: STEER, class: 'pad-lever', at: stick, size: 116 },
  key('rise', 'Up', { ...big, size: 80 }),
  key('boost', 'Boost', { ...big, size: 80 }),
  key('sink', 'Down', { dx: -138, dy: -104, size: 62 }),
  key('noseUp', 'Up', { ...noseUp, size: 62 }),
  key('noseDown', 'Down', { dx: -138, dy: -104, size: 62 }),
  key('fly', 'Fly', { ...fly, size: 62 }),
];

const LANDSCAPE = {
  stick: { x: 0.12, y: 0.65 },
  big: { dx: -56, dy: -112 },
  fly: { dx: -138, dy: -168 },
  noseUp: { dx: -206, dy: -104 },
};
const PORTRAIT = {
  stick: { x: 0.2, y: 0.8 },
  big: { dx: -56, dy: -120 },
  fly: { dx: -50, dy: -204 },
  noseUp: { dx: -50, dy: -204 },
};

export const EXPLORER = {
  id: 'explorer',
  name: 'Explorer',
  about: 'A stick on the left; jump, fly, up and down on the right',
  layouts: {
    landscape: { items: itemsWith(LANDSCAPE) },
    portrait: { items: itemsWith(PORTRAIT) },
  },
};
