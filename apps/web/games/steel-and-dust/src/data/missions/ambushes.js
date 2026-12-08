// a wave in a mission spec that ambushes the hero instead of walking in (src/data/ambush.js):
// dropping out of the trees or off the towers and ironwork overhead, bursting out of the sand,
// racing in across a lake in the raiders' engine boats, or waiting hidden behind a cover on the
// road. A hiding wave's first raider hides behind the zone's cover at offset `cover` (the `at` of
// one of its `covers`) and gives himself away by its `tell`; the rest walk in. A tell is
// { sprite, period, glintRange, burst, flush }: the road's dressing piece whose frames play on the
// cover's top while he waits, a frame every `period` ticks, glints beside it once a hero is within
// `glintRange`, the road's 'leaves' or 'grit' thrown up as he leaps, and a piece that plays its
// frames once over the cover as he goes (`flush`, a bird taking off)
export const dropIn = (kinds) => ({ kinds, ambush: 'drop' });

export const burrowIn = (kinds) => ({ kinds, ambush: 'burrow' });

export const boatIn = (kinds) => ({ kinds, ambush: 'boat' });

export const hideIn = (kinds, { cover, tell }) => ({ kinds, ambush: 'hide', cover, tell });
