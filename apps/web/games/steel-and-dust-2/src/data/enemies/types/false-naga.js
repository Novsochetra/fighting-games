import { BOSS_BODIES } from '../boss-bodies.js';

const GUARD = { frontArm: 1.35, frontForearm: -0.95, weaponAngle: -2.4 };

// the False Naga: a machine from another world that sank into the deepest pool of Neak Pean, took the
// shape of the two stone nagas that hold its island, and holds back the healing water. It lives in the
// island's pools (`inPools`, sim/bosses/false-naga-*.js) and rises beside and behind the paving; beaten
// it breaks and sinks, and the water is free (`yields`). A blow pushes it no further than `sways` takes
// it, and hurts it by `shedsBlows` of itself until it rests
export const FALSE_NAGA = {
  falseNaga: {
    name: 'False Naga',
    sprite: 'falseNaga',
    ...BOSS_BODIES.falseNaga,
    hp: 280,
    speed: 1,
    range: 34,
    palette: 'brute',
    weapon: 'knife',
    voicePitch: 0.6,
    scale: 1.5,
    armor: true,
    boss: true,
    wades: true,
    inPools: true,
    fightsAlone: true,
    sways: 1.4,
    shedsBlows: 0.55,
    surfaces: { ticks: 292, depth: 96 },
    yields: {
      from: 'falseNagaStops',
      banner: 'The False Naga is still',
      sub: 'The healing water is free',
      time: 94,
      // it is not still yet as the last blow lands: sim/bosses/false-naga-freed.js says it once it is
      isToldLater: true,
      place: { x: 192, y: 34, scale: 2, plate: 'waterPlate' },
    },
    guardPose: GUARD,
    fxStyle: 'pool',
  },
};
