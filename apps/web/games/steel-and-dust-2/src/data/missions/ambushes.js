// a wave in a mission spec that ambushes the hero instead of walking in (src/data/ambush.js):
// dropping out of the trees or off the towers and ironwork overhead, bursting out of the sand,
// racing in across a lake in the raiders' engine boats, coming up out of the water, or waiting hidden
// behind a cover on the road. A hiding wave's first raider hides behind the zone's cover at offset `cover` (the `at` of
// one of its `covers`) and gives himself away by its `tell`; the rest walk in. A tell is
// { sprite, period, glintRange, burst, flush }: the road's dressing piece whose frames play on the
// cover's top while he waits, a frame every `period` ticks, glints beside it once a hero is within
// `glintRange`, the road's 'leaves' or 'grit' thrown up as he leaps, and a piece that plays its
// frames once over the cover as he goes (`flush`, a bird taking off)
export const dropIn = (kinds) => ({ kinds, ambush: 'drop' });

export const burrowIn = (kinds) => ({ kinds, ambush: 'burrow' });

// `boat`: the wave's own, in place of its zone's (`raiderBoat`), a kind of `BOAT_KINDS`, or the one from
// behind and the one from ahead; either may be a list, for boats that lie side by side to differ
export const boatIn = (kinds, boat = null) => ({ kinds, ambush: 'boat', ...(boat && { boat }) });

// raiders who come up out of the water beside the floor (sim/hazards/lurkers.js): each of the wave's
// kinds that dives (`dives` in its type) waits under a reed at one of `spots`, offsets from the zone's
// left wall, the free one nearest to the hero, or wherever there is water by him if it names none; the
// rest of the wave walks in. Any wave may come so, the last of a zone too
export const surfaceIn = (kinds, spots = null) => ({
  kinds,
  ambush: 'surface',
  ...(spots && { spots }),
});

// raiders who come up the river in pairs and leap up onto the bridge from their boats, one boat
// moored at each of `spots`, offsets from the zone's left wall (sim/hazards/bridge-boats.js), in a
// `boat` of their road's own
export const berthIn = (kinds, spots, boat = null) => ({
  kinds,
  ambush: 'berth',
  spots,
  ...(boat && { boat }),
});

export const hideIn = (kinds, { cover, tell }) => ({ kinds, ambush: 'hide', cover, tell });
