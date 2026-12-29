// the Roof Hanger: a lean climber with a hooked pick in each hand and a rope on his shoulder. He
// waits under the cave's roof and lets go on his rope on any road (`dropsIn`, `waitsOn: 'roof'`);
// hurt twice he goes back up it for a moment, or throws himself back where there is no roof
// (brains/enemy/hanger.js). He strikes with one hook and then both, and drags the hero in with a
// hook thrown on the rope
export const HANGER_RAIDERS = {
  hanger: {
    name: 'Roof Hanger',
    sprite: 'hanger',
    hp: 30,
    speed: 1.15,
    range: 20,
    palette: 'cutter',
    weapon: 'knife',
    voicePitch: 1.1,
    attackMove: 'hangerHook',
    lunge: true,
    lungeMove: 'hangerPull',
    lungeFar: 60,
    lungeChance: 0.02,
    dropsIn: true,
    waitsOn: 'roof',
    roofRope: true,
    dropStrip: 'drop',
    airStrip: 'hop',
    turnStrip: 'turn',
    bounceFrame: 6,
    // he lands in a crouch before he lunges, so his drop has a move of its own
    slamMove: 'hangerSlam',
    strips: { hangerSlam: 'land' },
    guardPose: { frontArm: 1.2, frontForearm: 0.2, weaponAngle: 0.1 },
  },
};
