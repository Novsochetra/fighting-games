// how the dead tree's dust goes up as it lands across the gully, set out by hand so the lying trunk is seen
// between the clouds: the great plume where its crown strikes, then lower ones back along it as the blow
// runs to its root, and what the air under it drives off the gully's floor. `along` is the share of its
// length back from the crown, `up` how far over its walk line (`onFloor` over the floor under it), `delay`
// the ticks after it lands, `front` for a low rag that runs over the fighters' feet
export const DEADWOOD_CLOUDS = [
  { sprite: 'deadwoodPlume', along: 0.01, up: -8, delay: 0 },
  { sprite: 'deadwoodPuff', along: 0.2, up: 9, delay: 2, turned: true },
  { sprite: 'deadwoodPuff', along: 0.14, up: -26, delay: 3 },
  { sprite: 'deadwoodPuff', along: 0.37, up: -9, delay: 5, turned: true },
  { sprite: 'deadwoodPuff', along: 0.67, up: 2, delay: 7 },
  { sprite: 'deadwoodWisp', along: 0.98, up: -3, delay: 10 },
  { sprite: 'deadwoodPuff', along: 0.4, onFloor: true, up: -2, delay: 5 },
  { sprite: 'deadwoodWisp', along: 0.57, onFloor: true, up: 1, delay: 7, turned: true },
  { sprite: 'deadwoodPuff', along: 0.84, onFloor: true, up: -5, delay: 10, turned: true },
  { sprite: 'deadwoodWisp', along: 0.1, up: 0, delay: 1, front: true },
  { sprite: 'deadwoodWisp', along: 0.33, up: -4, delay: 6, turned: true, front: true },
];

// the splinters that fly off it: most from the crown, where it breaks, fewer the nearer its root
export const DEADWOOD_SPLINTERS = { count: 38, curls: 0.2, late: 9, over: 34 };
