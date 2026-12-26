// the pale gold he leaves, by the strip his blow is drawn with, as he strikes in the same poses
// whatever he holds: a painted `sweep` of the blade, `ahead` of his feet and `up` from them (`turned`
// over where the blade goes up, and swung again every `again` ticks of a spin), and `shadows` of his
// own body where he lunges or dives, in `shadowFrame` where his own frame has a smear painted on it.
// Any move that rushes leaves shadows too. `moves` are the few that differ from the rest of their strip
const quick = (ahead, up) => ({ sprite: 'angkorSweepSmall', ahead, up });
const great = (ahead, up) => ({ sprite: 'angkorSweep', ahead, up });
const rising = (sweep) => ({ ...sweep, turned: true });

const SPIN = { ...quick(26, 20), again: 6 };

export const ANGKOR_FIGHT_TRAIL = {
  shadowEvery: 4,
  shadowLife: 12,
  dash: { every: 4 },
  moves: {
    DL: { sweep: quick(24, 18) },
  },
  strips: {
    slash1: { sweep: quick(26, 20) },
    slash2: { sweep: rising(quick(26, 22)) },
    spin_slash: { shadowFrame: ['spin_slash', 4], sweep: SPIN },
    thrust: { shadows: true, sweep: quick(34, 19) },
    rising_dragon: { shadowFrame: ['rising_dragon', 0], sweep: rising(great(24, 32)) },
    cleave: { shadowFrame: ['cleave', 5], sweep: great(28, 25) },
    air_slash: { sweep: quick(27, 19) },
    air_rising_cut: { sweep: rising(quick(24, 23)) },
    meteor_slash: { sweep: great(25, 22) },
    plunge: { shadows: true, shadowFrame: ['plunge', 1] },
  },
};
