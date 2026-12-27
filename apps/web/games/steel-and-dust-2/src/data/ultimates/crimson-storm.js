const JUGGLE = { launch: true, hitstun: 40, ultimate: true };
// nobody falls to a cut before it lights up, so the last hit always has them all to bring down
const CUT = { ...JUGGLE, damage: 4, spares: true };

export const CRIMSON_STORM = {
  name: 'Crimson Storm',
  summary:
    'His hook bites everyone on the screen and drags them all to his feet for six blows, then he cuts across the whole screen eight times. He kneels, every cut lights up at once, and they all fall.',
  damageText: '4 for the hook, 4 per blow, 4 per crossing, then 40',
  intro: 54,
  sidePanel: 'redstormFace',
  // the night laid behind every fighter: all of it at first and as the cuts light up
  night: { intro: 1, fight: 0.5 },
  // ticks for each frame of the hook's whirl
  whirlTicks: 3,
  throwAt: 58,
  // the chain flying out: [frame of hook_pull, ticks]
  flight: [
    [4, 3],
    [5, 3],
    [6, 3],
    [7, 5],
  ],
  haulTicks: 12,
  // each blow in his own strips: the frame it comes from, the one it strikes in, the ticks before it
  // strikes and those it takes in all
  blows: [
    { from: ['slash1', 1], sprite: ['slash1', 2], lead: 3, ticks: 10 },
    { from: ['hook_kick', 0], sprite: ['hook_kick', 1], lead: 3, ticks: 11 },
    { from: ['spin_slash', 2], sprite: ['spin_slash', 3], lead: 4, ticks: 10 },
    { from: ['slash2', 2], sprite: ['slash2', 3], lead: 3, ticks: 10 },
    { from: ['cleave', 2], sprite: ['cleave', 3], lead: 3, ticks: 10 },
    { from: ['rising_dragon', 0], sprite: ['rising_dragon', 2], lead: 3, ticks: 12 },
  ],
  // px either side of the screen's middle he crosses between; each crossing's cut and how far off the
  // road it takes him
  crossReach: 98,
  crossTicks: 9,
  crossings: [
    { cut: 'Low', up: 34 },
    { cut: 'Mid', up: 90 },
    { cut: 'Steep', up: 0 },
    { cut: 'Mid', up: 58 },
    { cut: 'Low', up: 30 },
    { cut: 'Low', up: 4 },
    { cut: 'Steep', up: 98 },
    { cut: 'Steep', up: 0 },
  ],
  kneelTicks: 18,
  riseTicks: 9,
  // from the crimson screen: the first cut, the ticks between two, the crescent, and the fall
  cutFrom: 4,
  cutEvery: 2,
  crescentAfter: 23,
  fallAfter: 42,
  winAfter: 20,
  end: 331,
  bite: { ...CUT, launch: false, knockback: [0, 0], hitstop: 4 },
  blow: { ...CUT, knockback: [0.4, -2.6], hitstop: 2, inTurn: true },
  crossing: { ...CUT, knockback: [0, -2.4], hitstop: 1 },
  reckoning: { ...JUGGLE, damage: 40, knockback: [3, -6.4], knockAway: true, hitstop: 8 },
};
