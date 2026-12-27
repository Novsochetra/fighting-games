const JUGGLE = { launch: true, hitstun: 40, ultimate: true };
// nobody falls before the cyclone goes up, so it always has them all to throw down
const BLOW = { ...JUGGLE, spares: true };

export const BLUE_CYCLONE = {
  name: 'Blue Cyclone',
  summary:
    'He throws his nunchaku in a great ring of blue fire: it cuts through them all, turns and flies back to his hand. Then he strikes ten times with it, high, low and at full chain. He lifts them all, whips from one to the next in the air with a blue shadow on the other side, and smashes them down. Then his chain whips up a cyclone of blue fire that carries them round, and one last swing sends it up in a great blast.',
  damageText:
    '3 each way for the throw, 3 per blow and shadow, 10 for the smash, 3 per turn, then 33',
  intro: 54,
  sidePanel: 'bluetigerFace',
  // the night laid behind every fighter: all of it at first and while the cyclone turns
  night: { intro: 1, fight: 0.42 },
  throwAt: 56,
  // ticks he winds up, then those his nunchaku flies out, turns at the end and flies back, and those
  // he takes to catch it
  windTicks: 6,
  outTicks: 12,
  turnTicks: 3,
  backTicks: 11,
  catchTicks: 8,
  // px: how far his nunchaku flies at least, how far past the last raider, how near the screen's edge,
  // how high over the road, and how far from its middle it strikes
  thrown: { least: 110, past: 16, edge: 30, up: 30, hand: 24, radius: 26 },
  // each blow in his own strips: the frame it comes from, the one it strikes in, the ticks before it
  // strikes and those it takes in all, and how far off the raider he stands, in px
  blows: [
    { from: ['chain_combo', 1], sprite: ['chain_combo', 2], lead: 3, ticks: 7, reach: 28 },
    { from: ['chain_combo', 2], sprite: ['chain_combo', 3], lead: 3, ticks: 7, reach: 22 },
    { from: ['chain_combo', 4], sprite: ['chain_combo', 2], lead: 3, ticks: 8, reach: 28 },
    { from: ['chain_combo', 1], sprite: ['chain_combo', 0], lead: 3, ticks: 9, reach: 44 },
    { from: ['chain_eight', 0], sprite: ['chain_eight', 1], lead: 2, ticks: 6, reach: 24 },
    { from: ['chain_eight', 2], sprite: ['chain_eight', 3], lead: 2, ticks: 6, reach: 24 },
    { from: ['chain_eight', 4], sprite: ['chain_eight', 5], lead: 2, ticks: 6, reach: 24 },
    { from: ['chain_combo', 5], sprite: ['chain_combo', 6], lead: 4, ticks: 12, reach: 52 },
    { from: ['nunchaku_storm', 6], sprite: ['nunchaku_storm', 7], lead: 2, ticks: 7, reach: 26 },
    { from: ['cleave', 2], sprite: ['cleave', 3], lead: 4, ticks: 11, reach: 22 },
  ],
  riseLead: 4,
  riseTicks: 14,
  // px he is over the road as he lifts them (his picture is drawn higher in its frame), those he
  // strikes from in the air, and those he climbs to before he drops
  liftUp: 14,
  airUp: 24,
  hangUp: 48,
  airBlows: [
    { from: ['chain_air', 0], sprite: ['chain_air', 1], lead: 3, ticks: 8, reach: 26 },
    { from: ['chain_air', 1], sprite: ['chain_air', 2], lead: 3, ticks: 8, reach: 22 },
    { from: ['chain_air', 3], sprite: ['chain_air', 4], lead: 3, ticks: 8, reach: 34 },
    { from: ['chain_air', 0], sprite: ['chain_air', 1], lead: 3, ticks: 8, reach: 26 },
    { from: ['chain_air', 3], sprite: ['chain_air', 4], lead: 3, ticks: 10, reach: 34 },
  ],
  hangTicks: 14,
  diveTicks: 5,
  slamTicks: 8,
  chargeTicks: 14,
  cycloneTicks: 60,
  cycloneEvery: 10,
  // how the cyclone carries them: px to each side of him, up from the road, and ticks to a turn
  orbit: { reach: 54, low: 30, high: 92, ticks: 24 },
  end: 363,
  blow: { ...BLOW, damage: 3, knockback: [0.4, -2.4], hitstop: 1, inTurn: true },
  fling: { ...BLOW, damage: 3, knockback: [1.2, -3], hitstop: 1, inTurn: true },
  haul: { ...BLOW, damage: 3, knockback: [2.4, -2.6], hitstop: 1, inTurn: true },
  rise: { ...BLOW, damage: 4, knockback: [0.4, -5], hitstop: 3 },
  airBlow: { ...BLOW, damage: 3, knockback: [0, -1], hitstop: 1, inTurn: true },
  smash: { ...BLOW, damage: 10, knockback: [0, -2], hitstop: 4 },
  whirl: { ...BLOW, damage: 3, knockback: [0, -2], hitstop: 0 },
  blast: { ...JUGGLE, damage: 33, knockback: [5.4, -4.6], hitstop: 6 },
};
