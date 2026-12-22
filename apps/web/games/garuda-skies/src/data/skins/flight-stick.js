const STEER = { up: 'up', right: 'right', down: 'down', left: 'left' };

const key = (id, label, at, { size, tone = 'plain' }) => ({
  id,
  kind: 'button',
  inputs: [id],
  label,
  class: `sky-key sky-${tone}`,
  at,
  size,
});

// The stick sits under the left thumb. Boost is the biggest key, as it is held; fire and roll lie on
// the arc the right thumb swings through.
const itemsWith = (stickAt) => [
  {
    id: 'stick',
    kind: 'stick',
    inputs: STEER,
    class: 'sky-stick',
    at: stickAt,
    size: 124,
  },
  key('burner', 'BOOST', { x: 1, y: 1, dx: -58, dy: -56 }, { size: 88, tone: 'orange' }),
  key('fire', 'FIRE', { x: 1, y: 1, dx: -148, dy: -44 }, { size: 72, tone: 'red' }),
  key('roll', 'ROLL', { x: 1, y: 1, dx: -132, dy: -128 }, { size: 66, tone: 'teal' }),
  key('view', 'VIEW', { x: 1, y: 1, dx: -46, dy: -148 }, { size: 52 }),
  key('pause', 'II', { x: 1, y: 0, dx: -28, dy: 28 }, { size: 44 }),
];

export const FLIGHT_STICK = {
  id: 'flight-stick',
  name: 'Flight stick',
  about: 'A stick on the left; boost, fire, roll and view on the right',
  layouts: {
    landscape: { items: itemsWith({ x: 0.13, y: 0.74 }) },
    portrait: { items: itemsWith({ x: 0.22, y: 0.86 }) },
  },
};
