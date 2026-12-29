// the Gong Bearer holds a bronze gong before him on its rope. Light blows from the front ring off it
// while he stands, walks or shoves; a jump clears its top (`shieldTop`), and it is aside while he
// swings or beats it. `gong` gives him his own brain: a shove up close, and from a way off three
// beats that wake the roost (brains/enemy/gong-bearer.js)
export const GONG_BEARER = {
  gongman: {
    name: 'Gong Bearer',
    sprite: 'gongman',
    hp: 88,
    speed: 0.46,
    range: 24,
    palette: 'brute',
    weapon: 'hammer',
    voicePitch: 0.7,
    shield: true,
    shieldTop: 18,
    gong: true,
    blockSound: 'gongRing',
    hint: 'gong',
    attackMove: 'gongSwing',
    turns: { ticks: 20, past: 6 },
    airStrip: 'hop',
    scale: 1.12,
    guardPose: { frontArm: 0.6, frontForearm: -0.9, weaponAngle: -1.57 },
  },
};
