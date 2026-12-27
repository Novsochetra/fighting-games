// the Angkor Warrior: he raises his dav and light climbs round him, then all goes black and he cuts
// through the raiders again and again, too fast to follow; each pass leaves a cut of gold hanging on
// its raider and a copy of himself in light where he stopped. He stands still, and every cut lands at
// once as the copies swing with him; then he leaps and turns over in the air with his dav drawing a
// ring round him, lands, and light springs out of the road away from him to both edges of the screen
export const THOUSAND_CUTS = {
  name: 'Thousand Cuts',
  summary:
    'Cuts through the raiders again and again in the dark, leaving gold cuts hanging and copies of himself in light; every cut lands at once, then he rolls through the air behind his blade and light springs out of the road where he lands.',
  damageText: '3 + 7 per cut, 3 per turn in the air, then 20',
  intro: 46,
  sidePanel: 'angkorFace',
  night: { intro: 1, fight: 0.5 },
  poseTicks: 5,
  passesAt: 50,
  // ticks he winds up on the frame before a pass's strike, and ticks he takes to cross the raider
  windTicks: 2,
  crossTicks: 4,
  // the passes: each one's [strip, strike frame] and the ticks it takes, quicker as they go; the
  // overhead cut that ends them is held longest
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
  // ticks after the cuts land that the copies go out
  fadeAfter: 10,
  leapAt: 158,
  leapHeight: 58,
  // px he leaps, into the middle of the raiders on the side with more of them, or `open` with nobody
  // there
  leapReach: [24, 110],
  leapOpen: 60,
  // ticks he leaps before he starts to turn over, and between the blows of his turning blade, which
  // reaches `turnReach` px to each side
  turnAfter: 4,
  turnEvery: 8,
  turnReach: 60,
  landAt: 192,
  // the light runs `lightStep` px further along the road every `lightEvery` ticks, from `lightStart`
  // px beside him, and springs `lightSprings` times on each side, each a little lower
  lightStart: 44,
  lightStep: 38,
  lightEvery: 3,
  lightSprings: 8,
  end: 244,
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
  turn: {
    damage: 3,
    knockback: [0.3, -3],
    launch: true,
    hitstop: 1,
    hitstun: 30,
    ultimate: true,
    spares: true,
  },
  burst: {
    damage: 20,
    knockback: [3, -7],
    launch: true,
    knockAway: true,
    hitstop: 9,
    hitstun: 30,
    ultimate: true,
  },
};
