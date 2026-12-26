// the Angkor Warrior: he raises his dav and cuts through the raiders again and again, too fast to
// follow; each pass leaves a cut of gold hanging on its raider and his own shape carved in sandstone
// where he stopped, like the Bayon's reliefs. He stands still, and every cut lands at once as the
// carvings swing with him and crumble; then he leaps at the raiders and drives the dav into the road,
// and the sweep of gold flies off it along the road to both edges of the screen
export const THOUSAND_CUTS = {
  name: 'Thousand Cuts',
  summary:
    'Cuts through the raiders again and again, leaving gold cuts hanging and his shape carved in stone; every cut lands at once, then he leaps and sends a great blade of gold along the ground.',
  damageText: '3 + 7 per cut + 26',
  intro: 46,
  poseTicks: 10,
  passesAt: 50,
  // ticks he winds up on the frame before a pass's strike, and ticks he takes to cross the raider
  windTicks: 2,
  crossTicks: 4,
  // the passes, in his sword row whatever he holds: each one's [strip, strike frame] and the ticks it
  // takes, quicker as they go; the overhead cut that ends them is held longest
  passes: [
    { sprite: ['slash1', 2], ticks: 12 },
    { sprite: ['slash2', 3], ticks: 11 },
    { sprite: ['spin_slash', 3], ticks: 11 },
    { sprite: ['thrust', 3], ticks: 10 },
    { sprite: ['rising_dragon', 2], ticks: 10 },
    { sprite: ['air_slash', 2], ticks: 9 },
    { sprite: ['cleave', 3], ticks: 14 },
  ],
  // px past the raider he stops after cutting through it
  beyond: 36,
  // he stands still with the dav lowered; then every cut lands at once
  releaseAt: 145,
  // ticks after the cuts land that the carvings crumble
  crumbleAfter: 10,
  leapAt: 158,
  leapHeight: 52,
  // px he leaps: up to `short` of the nearest raider on the side with more of them, within `reach`,
  // or `open` with nobody there
  leapShort: 34,
  leapReach: [24, 96],
  leapOpen: 48,
  chopAt: 176,
  // px the sweep flies along the road in a tick, for how many ticks (the width of the screen), and
  // px from his feet to where it starts
  waveSpeed: 14,
  waveTicks: 28,
  waveStart: 22,
  end: 230,
  cut: {
    damage: 3,
    knockback: [0, 0],
    hitstop: 2,
    hitstun: 120,
    ultimate: true,
    inTurn: true,
  },
  sever: {
    damage: 7,
    knockback: [0.8, -3.4],
    launch: true,
    hitstop: 6,
    hitstun: 30,
    ultimate: true,
    inTurn: true,
  },
  split: {
    damage: 26,
    knockback: [3, -7],
    launch: true,
    knockAway: true,
    hitstop: 9,
    hitstun: 30,
    ultimate: true,
  },
};
