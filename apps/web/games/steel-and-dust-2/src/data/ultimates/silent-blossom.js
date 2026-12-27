const JUGGLE = { launch: true, hitstun: 40, ultimate: true };
// nobody falls before the tree fades, so every cut has someone to land on
const CUT = { ...JUGGLE, spares: true };

export const SILENT_BLOSSOM = {
  name: 'Silent Blossom',
  summary:
    'He goes in a cloud of petals. Then he cuts from every side, there and gone, each cut faster than the last, and passes through them all behind one great pink crescent. He stands still with his back to them, under a cherry tree in front of the moon. He flicks his sword, and every cut lands at once.',
  damageText: '3 per cut, 10 for the crescent, then 48',
  intro: 54,
  sidePanel: 'blossomroninFace',
  // the night laid behind every fighter: all of it at first and under the tree
  night: { intro: 1, fight: 0.72 },
  goneAt: 60,
  // ticks nobody sees him before the first cut
  goneTicks: 14,
  // each cut: the frame it is drawn in, the side of the raider he is on, how far off and how high over
  // him, in px, and the ticks until he is somewhere else
  cuts: [
    { sprite: ['moon_slide', 4], side: -1, reach: 34, up: 0, ticks: 9 },
    { sprite: ['twin_moons', 2], side: 1, reach: 30, up: 0, ticks: 8 },
    { sprite: ['turning_cut', 4], side: -1, reach: 38, up: 6, ticks: 7 },
    { sprite: ['rising_blossom', 4], side: 1, reach: 16, up: -4, ticks: 6 },
    { sprite: ['air_rising_cut', 2], side: -1, reach: 18, up: 12, ticks: 6 },
    { sprite: ['white_moon', 2], side: 1, reach: 34, up: 0, ticks: 5 },
    { sprite: ['falling_petal', 2], side: -1, reach: 24, up: 26, ticks: 5 },
    { sprite: ['petal_ring', 2], side: 1, reach: 18, up: 4, ticks: 4 },
    { sprite: ['twin_moons', 1], side: -1, reach: 26, up: 0, ticks: 4 },
    { sprite: ['thrust', 3], side: 1, reach: 42, up: 0, ticks: 4 },
    { sprite: ['running_cut', 2], side: -1, reach: 18, up: 8, ticks: 4 },
    { sprite: ['turning_cut', 4], side: 1, reach: 38, up: 0, ticks: 3 },
    { sprite: ['falling_petal', 2], side: -1, reach: 24, up: 26, ticks: 3 },
    { sprite: ['moon_slide', 4], side: 1, reach: 34, up: 0, ticks: 3 },
    { sprite: ['twin_moons', 4], side: -1, reach: 28, up: 0, ticks: 3 },
    { sprite: ['rising_blossom', 4], side: 1, reach: 16, up: -4, ticks: 3 },
    { sprite: ['white_moon', 2], side: -1, reach: 34, up: 6, ticks: 3 },
    { sprite: ['petal_ring', 5], side: 1, reach: 18, up: 4, ticks: 4 },
  ],
  // px from the middle of the screen he starts the last pass from and comes to rest at
  passReach: 112,
  passTicks: 7,
  settleTicks: 12,
  stillTicks: 34,
  // ticks the net of cuts stands on the screen before it lets go
  cutsTicks: 16,
  end: 288,
  cut: { ...CUT, damage: 3, knockback: [0.3, -2.4], hitstop: 1, inTurn: true },
  pass: { ...CUT, damage: 10, knockback: [0.4, -3], hitstop: 2 },
  reckoning: { ...JUGGLE, damage: 48, knockback: [3.4, -6], knockAway: true, hitstop: 8 },
};
