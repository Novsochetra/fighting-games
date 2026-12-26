const JUGGLE = { launch: true, hitstun: 40, ultimate: true };
// nobody falls before the lightning runs over the floor, so it always has them all to bring down
const BLOW = { ...JUGGLE, spares: true };

export const WRATH_OF_THUNDER = {
  name: 'Wrath of Thunder',
  summary:
    'Ten staff blows, then he lifts them all into the air, where his blue shadows strike from both sides. He rolls through them like a wheel and slams them into the ground, a thunderbolt strikes his staff in the dark, and lightning runs over the floor.',
  damageText: '3 per blow and shadow, 5 per roll, 12 for the slam, then 40',
  intro: 54,
  sidePanel: 'thundermasterFace',
  // the night laid behind every fighter: all of it at first and as the thunderbolt strikes
  night: { intro: 1, fight: 0.42 },
  dashAt: 56,
  dashTicks: 8,
  // each blow in his own strips: the frame it comes from, the one it strikes in, the ticks before it
  // strikes and those it takes in all, and how far off the raider he stands, in px
  blows: [
    { from: ['thunder_lance', 1], sprite: ['thunder_lance', 3], lead: 4, ticks: 12, reach: 34 },
    { from: ['slash1', 1], sprite: ['slash1', 2], lead: 4, ticks: 11, reach: 24 },
    { from: ['slash2', 2], sprite: ['slash2', 3], lead: 4, ticks: 11, reach: 20 },
    { from: ['storm_wheel', 4], sprite: ['storm_wheel', 7], lead: 4, ticks: 10, reach: 18 },
    { from: ['ult', 1], sprite: ['ult', 1], lead: 3, ticks: 9, reach: 22 },
    { from: ['ult', 2], sprite: ['ult', 2], lead: 2, ticks: 7, reach: 24 },
    { from: ['ult', 3], sprite: ['ult', 3], lead: 2, ticks: 7, reach: 26 },
    { from: ['ult', 4], sprite: ['ult', 4], lead: 2, ticks: 7, reach: 22 },
    { from: ['ult', 5], sprite: ['ult', 6], lead: 4, ticks: 11, reach: 26 },
    { from: ['cleave', 2], sprite: ['cleave', 3], lead: 4, ticks: 12, reach: 26 },
  ],
  riseLead: 4,
  riseTicks: 12,
  // his shadow that strikes each time: the frame of thunder_shade, the side it comes from, and where
  // the tip of its staff is, in px ahead of its feet and up from them
  shadows: [
    { frame: 0, side: -1, tip: [25, 5] },
    { frame: 1, side: 1, tip: [12, 41] },
    { frame: 2, side: -1, tip: [28, 26] },
    { frame: 0, side: 1, tip: [25, 5] },
    { frame: 1, side: -1, tip: [12, 41] },
    { frame: 2, side: 1, tip: [28, 26] },
  ],
  shadowEvery: 7,
  // px he spins over the road, and those he hangs over it before the slam
  spinUp: 26,
  hangUp: 36,
  rolls: 3,
  rollTicks: 10,
  hangTicks: 15,
  diveTicks: 4,
  slamTicks: 4,
  // ticks from the dark at which the thunderbolt strikes, each time from the other side
  bolts: [0, 11, 22, 30],
  darkTicks: 42,
  // the tip of the staff he slammed down, px ahead of his feet
  staffTip: 30,
  end: 352,
  blow: { ...BLOW, damage: 3, knockback: [0.4, -2.4], hitstop: 1, inTurn: true },
  rise: { ...BLOW, damage: 4, knockback: [0.4, -5], hitstop: 3 },
  shadow: { ...BLOW, damage: 3, knockback: [0, -1], hitstop: 1, inTurn: true },
  roll: { ...BLOW, damage: 5, knockback: [0, -1], hitstop: 2, inTurn: true },
  slam: { ...BLOW, damage: 12, knockback: [0, -1], hitstop: 4 },
  wrath: { ...JUGGLE, damage: 40, knockback: [0, -1], hitstop: 4 },
};
