const GUARD = { frontArm: 1.35, frontForearm: -0.95, weaponAngle: -2.4 };

// the two guardian lions of Sambor Prei Kuk's stair, one health between them (bosses/pair.js). They
// `rest` when beaten: stone again, whole
const LION = {
  name: 'Singha',
  fallText: 'The lions rest',
  // red and gold words lie on red brick and a gold sky on their terrace
  edgedText: true,
  hurtShape: [19, 33, 38, 33],
  halfWidth: 20,
  head: { ahead: 14, up: 34 },
  mouth: { ahead: 16, up: 23 },
  ringLook: 'lionHowl',
  material: 'sandstone',
  hp: 345,
  speed: 0.6,
  range: 44,
  palette: 'brute',
  weapon: 'none',
  voicePitch: 0.45,
  scale: 1.5,
  armor: true,
  boss: true,
  rests: true,
  fightsAlone: true,
  crushed: 'lionStunned',
  // wider than its four paws stand, and softer row by row: a beast of stone presses on the flags
  shadow: {
    color: 'stoneShadow',
    aside: 3,
    rows: [
      [56, 0.4],
      [70, 0.7],
      [76, 0.62],
      [70, 0.48],
      [58, 0.32],
      [42, 0.18],
    ],
  },
  rootGlow: 'amber',
  rootSprite: 'spLionRoot',
  guardPose: GUARD,
};

export const STONE_BOSSES = {
  // the Roarer leads: the mission's boss, whose health it is
  singha: { ...LION, sprite: 'singha', twin: 'singhaMoss' },
  // the Watcher, quicker on its feet and fond of high places; it carries its head lower
  singhaMoss: {
    ...LION,
    sprite: 'singhaMoss',
    speed: 0.72,
    voicePitch: 0.55,
    head: { ahead: 14, up: 31 },
    mouth: { ahead: 16, up: 18 },
  },
};
