const JUGGLE = { launch: true, hitstun: 30, ultimate: true };

export const SHADOW_CREW = {
  name: 'Shadow Crew',
  summary:
    'Rushes the raiders, spins on his head while his fire shadows strike from both sides, then dives and one great wave of fire takes the road.',
  damageText: '4 per blow, 3 per shadow, then 6 + 8 + 26',
  intro: 54,
  bareHanded: true,
  sidePanel: 'breakspinFace',
  // the night laid behind every fighter, not over the raiders: all of it at first, then half
  night: { intro: 1, fight: 0.55 },
  rushAt: 58,
  zipTicks: 3,
  windTicks: 2,
  blows: [
    { sprite: ['slash1', 2], ticks: 8 },
    { sprite: ['slash2', 3], ticks: 8 },
    { sprite: ['spin_slash', 3], ticks: 8 },
    { sprite: ['side_kick', 2], ticks: 9 },
    { sprite: ['slash1', 2], ticks: 7 },
    { sprite: ['air_slash', 2], ticks: 7 },
    { sprite: ['slash2', 3], ticks: 7 },
    { sprite: ['air_rising_cut', 2], ticks: 8 },
    { sprite: ['cleave', 2], ticks: 9 },
  ],
  // his shadows, in the order they strike, this many ticks apart
  crew: [
    ['air_slash', 2],
    ['slash2', 3],
    ['air_rising_cut', 2],
    ['side_kick', 2],
    ['slash1', 2],
    ['air_slash', 2],
    ['drop_kick', 2],
    ['slash2', 3],
    ['air_rising_cut', 2],
    ['side_kick', 2],
  ],
  crewEvery: 4,
  // from the end of the crew: the kick up, the top of his jump, the dive and the blow it lands
  riseTicks: 20,
  hangTicks: 6,
  diveTicks: 9,
  riseHeight: 62,
  diveReach: 34,
  // ticks the world stands still in black and light on the last blow
  blackTicks: 22,
  winAfter: 16,
  end: 272,
  blow: { ...JUGGLE, damage: 4, knockback: [0.6, -3.2], hitstop: 2, inTurn: true, blow: 1 },
  shadow: { ...JUGGLE, damage: 3, knockback: [0.2, -3.2], hitstop: 1, inTurn: true, blow: 0.8 },
  kickUp: { ...JUGGLE, damage: 6, knockback: [0.5, -6.4], hitstop: 5, blow: 1.2 },
  landing: { ...JUGGLE, damage: 8, knockback: [0.4, -2], hitstop: 22, blow: 1.6 },
  wave: {
    ...JUGGLE,
    damage: 26,
    knockback: [3.4, -6.6],
    knockAway: true,
    hitstop: 8,
    burn: 90,
  },
};
