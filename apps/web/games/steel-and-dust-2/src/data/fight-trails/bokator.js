// the gold each of his moves leaves: a `sweep` of painted gold behind the limb that strikes, `ahead`
// of his feet and `up` from them (`turned` over for a blow that comes down, and swung again every
// `again` ticks of a spin); `shadows` of his own body while he rushes or dives, in `shadowFrame`
// where his own frame has a smear or a crash painted on it; and a `burst` where the blow lands. A
// blow that sends a lion, or a heavy one with its own gold star, has no burst. A `dash`
// leaves a shadow `every` so many ticks
const quick = (ahead, up) => ({ sprite: 'bokatorSweepSmall', ahead, up });
const great = (ahead, up) => ({ sprite: 'bokatorSweep', ahead, up });
const falling = (sweep) => ({ ...sweep, turned: true });

const SPIN = { ...quick(18, 23), again: 6 };
const BURST = 'bokatorBurst';

export const BOKATOR_FIGHT_TRAIL = {
  shadowEvery: 3,
  shadowLife: 9,
  dash: { every: 4 },
  moves: {
    L1: { sweep: quick(16, 22) },
    L2: { sweep: quick(16, 20) },
    L3: { sweep: quick(18, 24) },
    L4: { sweep: quick(20, 22) },
    L5: { shadows: true, shadowFrame: ['rising_dragon', 3], sweep: great(17, 30), burst: BURST },
    DL: { sweep: falling(quick(18, 14)) },
    DA: { shadows: true, sweep: quick(20, 22) },
    LLK: { sweep: great(17, 28) },
    UK: { sweep: great(17, 30) },
    UL: { sweep: great(17, 30), burst: BURST },
    K1: { sweep: falling(great(19, 22)) },
    K2: { sweep: SPIN },
    K3: { shadows: true, sweep: great(20, 22) },
    C1: { shadows: true, sweep: great(20, 22) },
    C2: { shadows: true, shadowFrame: ['spin_slash', 4], sweep: SPIN },
    S1: { sweep: falling(great(19, 22)), burst: BURST },
    S2: { sweep: great(17, 30), burst: BURST },
    S3: { shadows: true, sweep: great(20, 22) },
    AL: { sweep: quick(16, 20) },
    AL2: { sweep: quick(18, 25) },
    AL3: { sweep: quick(18, 24) },
    AK: { sweep: falling(great(17, 20)) },
    ADK: { shadows: true, shadowFrame: ['plunge', 1] },
    ADL: { sweep: falling(quick(15, 14)) },
    AS: { shadows: true, shadowFrame: ['meteor_slash', 2], burst: BURST },
  },
};
