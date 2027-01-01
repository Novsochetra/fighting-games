// the raiders' stone hoist, up the temple's outer wall: level ground lies under it on the Moat's landing, whose
// edge it reaches, and on the wall's top over the Courts
export const MOAT_EXIT = {
  kind: 'lift',
  at: 1100,
  width: 52,
  arriveAt: 20,
  ride: 560,
  brace: 30,
  ease: [50, 60],
  board: [8, 4],
  driftOver: [0.3, 0.64],
  standAboard: true,
  opening: false,
  art: 'sdHoist',
};

// the raiders' planks over the Courts' broken last floor: they give way, and he comes down in the drowned hall by the
// hole its ceiling has, on the landing under it, which is level from the zone's wall to offset 188
export const COURTS_EXIT = {
  kind: 'fall',
  at: 1392,
  width: 80,
  arriveAt: 72,
  ride: 156,
  brace: 40,
  ease: [14, 22],
  midFloor: 112,
  driftOver: [0.24, 0.76],
  standAboard: true,
  art: 'sdFall',
};

// the wall it goes up, as the Moat's last screen shows it, behind all that stands there
export const MOAT_EXIT_DRESS = [1080, 'moat-wall-high', 'behind', -6];

// the raiders' rope lift, up the old well over the hall's last landing and out into the morning beside the great tree:
// level ground lies under it at both ends
export const HALL_EXIT = {
  kind: 'lift',
  at: 1084,
  width: 64,
  arriveAt: 44,
  ride: 470,
  brace: 30,
  ease: [50, 60],
  board: [6, 6],
  driftOver: [0.48, 0.74],
  standAboard: true,
  opening: false,
  art: 'sdWell',
};
