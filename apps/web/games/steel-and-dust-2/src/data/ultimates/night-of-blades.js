const JUGGLE = { launch: true, hitstun: 40, ultimate: true };
// nobody falls before the last cut, so it always has them all to throw down
const BLOW = { ...JUGGLE, spares: true };

export const NIGHT_OF_BLADES = {
  name: 'Night of Blades',
  summary:
    'She goes from raider to raider with both swords, eight cuts, and her violet shadow strikes from the other side. She lifts them all, cuts them in the air and drops on them with both blades. The screen goes black: a storm of crossing cuts closes round them, and she is in all of it at once. Then she steps out, crosses her swords, and one great cross throws them all down.',
  damageText: '3 per cut and shadow, 10 for the drop, 2 per cut of the storm, then 25',
  intro: 54,
  sidePanel: 'nightviperFace',
  // the night laid behind every fighter: all of it at first and while the storm of cuts lasts
  night: { intro: 1, fight: 0.42 },
  rushAt: 56,
  // each blow in her own strips: the frame it comes from, the one it strikes in, the ticks before it
  // strikes and those it takes in all, how far off the raider she stands, in px, and whether her
  // shadow strikes it again from the other side (`twin`)
  blows: [
    { from: ['blade_dance', 1], sprite: ['blade_dance', 2], lead: 3, ticks: 7, reach: 24 },
    {
      from: ['blade_dance', 3],
      sprite: ['blade_dance', 4],
      lead: 3,
      ticks: 8,
      reach: 16,
      twin: true,
    },
    { from: ['blade_dance', 1], sprite: ['blade_dance', 5], lead: 3, ticks: 7, reach: 18 },
    {
      from: ['blade_dance', 3],
      sprite: ['blade_dance', 6],
      lead: 3,
      ticks: 8,
      reach: 22,
      twin: true,
    },
    { from: ['viper_ring', 0], sprite: ['viper_ring', 2], lead: 2, ticks: 7, reach: 24 },
    {
      from: ['blade_dance', 7],
      sprite: ['blade_dance', 8],
      lead: 3,
      ticks: 9,
      reach: 28,
      twin: true,
    },
    { from: ['blade_dance', 9], sprite: ['blade_dance', 10], lead: 3, ticks: 8, reach: 34 },
    {
      from: ['violet_arrow', 0],
      sprite: ['violet_arrow', 1],
      lead: 4,
      ticks: 12,
      reach: 38,
      twin: true,
    },
  ],
  riseLead: 4,
  riseTicks: 14,
  // px she is over the road as she lifts them, those she cuts from in the air, and those she climbs
  // to before she drops
  liftUp: 14,
  airUp: 24,
  hangUp: 50,
  airBlows: [
    {
      from: ['blade_air', 1],
      sprite: ['blade_air', 2],
      lead: 3,
      ticks: 8,
      reach: 26,
      twin: true,
    },
    {
      from: ['blade_air', 0],
      sprite: ['blade_air', 3],
      lead: 3,
      ticks: 8,
      reach: 24,
      twin: true,
    },
    {
      from: ['blade_air', 4],
      sprite: ['blade_air', 5],
      lead: 3,
      ticks: 8,
      reach: 20,
      twin: true,
    },
    {
      from: ['blade_air', 8],
      sprite: ['blade_air', 7],
      lead: 3,
      ticks: 8,
      reach: 18,
      twin: true,
    },
    {
      from: ['blade_air', 4],
      sprite: ['blade_air', 6],
      lead: 3,
      ticks: 10,
      reach: 18,
      twin: true,
    },
  ],
  hangTicks: 12,
  diveTicks: 5,
  slamTicks: 9,
  chargeTicks: 10,
  // where she is in the storm, one place after another: px beside its middle and up from the road,
  // and the frame she cuts in
  flashes: [
    { beside: -74, up: 8, sprite: ['blade_dance', 2] },
    { beside: 66, up: 52, sprite: ['blade_air', 5] },
    { beside: -48, up: 78, sprite: ['blade_air', 3] },
    { beside: 78, up: 0, sprite: ['blade_dance', 8] },
    { beside: -82, up: 44, sprite: ['blade_air', 2] },
    { beside: 34, up: 84, sprite: ['blade_air', 6] },
    { beside: -56, up: 0, sprite: ['twin_lunge', 1] },
    { beside: 84, up: 32, sprite: ['blade_air', 2] },
    { beside: -30, up: 82, sprite: ['blade_air', 5] },
    { beside: 60, up: 0, sprite: ['violet_arrow', 1] },
    { beside: -78, up: 56, sprite: ['blade_air', 7] },
    { beside: 46, up: 70, sprite: ['blade_air', 6] },
  ],
  flashTicks: 6,
  // the raiders in the storm: px over the road, how far apart they hang, and how far they sway
  held: { up: 22, apart: 17, widest: 44, step: 12, sway: 3 },
  // px over the road the middle of the storm is, and how near the screen's edge it may come
  storm: { up: 54, edge: 118 },
  // she steps out this far from its middle and crosses her swords for so many ticks
  stepOut: 66,
  crossTicks: 24,
  end: 340,
  blow: { ...BLOW, damage: 3, knockback: [0.4, -2.4], hitstop: 1, inTurn: true },
  rise: { ...BLOW, damage: 4, knockback: [0.4, -5], hitstop: 3 },
  airBlow: { ...BLOW, damage: 3, knockback: [0, -1], hitstop: 1, inTurn: true },
  smash: { ...BLOW, damage: 10, knockback: [0, -2], hitstop: 4 },
  cut: { ...BLOW, damage: 2, knockback: [0, -2], hitstop: 0 },
  blast: { ...JUGGLE, damage: 25, knockback: [5.4, -4.6], hitstop: 6 },
};
