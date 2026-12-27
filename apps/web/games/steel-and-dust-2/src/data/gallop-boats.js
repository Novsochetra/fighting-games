// the log raft never crosses Balaha: it comes up from astern along the far side, so many rows further
// off that the lake is seen between its logs and our planks
const ASTERN = { row: 16, over: 44 };

// the boats of the Gallop (their pictures by concepts/stages/neak-pean/scripts/np_gallop_raft.py and
// np_gallop_rafts.py), painted `finer` than the road, so many of their pixels to one of its own:
// Balaha's long raft on clay jars, whose thatch is a second deck, and the raiders' rafts. A
// `puller` is an animal on a rope before the boat: its sheet, how far before the deck's end it is
// tied and the rope's own end on the deck (render/scene/gallop/pullers.js); `astern` is for a boat
// due in from ahead that comes from behind instead, its `row` further off until it is `over` px away
export const GALLOP_BOATS = {
  npRaft: {
    file: 'np-raft.png',
    width: 192,
    deckLeft: 4,
    topY: 46,
    finer: 2,
    calm: true,
    // where its lantern hangs; no halo about it, as it is day
    lamp: [86, 13],
    // the thatch, as long as the pole along its top: a hero walks off either end of it, down onto
    // the deck
    roofs: [[88, 68, 44, { open: true }]],
    carriesAir: true,
  },
  npBuffaloRaft: {
    file: 'np-buffalo-raft.png',
    width: 90,
    deckLeft: 0,
    topY: 25,
    finer: 2,
    crew: 3,
    // it stands more hits than the engine boats, or its whole crew would go down with it unfought
    hits: 6,
    // its back is seen broken till it is so far down, then the wreck
    breaks: 5,
    raceSpeed: 1.5,
    bowOver: 40,
    fallsBack: true,
    puller: { name: 'npBuffalo', lead: 44 },
    // one of its crew goes over on his pole (sim/gallop/vault.js)
    vaults: true,
  },
  npBuffaloRaftBreak: {
    file: 'np-buffalo-raft-break.png',
    ...{ width: 90, deckLeft: 5, topY: 25, finer: 2 },
  },
  npBuffaloRaftWreck: {
    file: 'np-buffalo-raft-wreck.png',
    ...{ width: 90, deckLeft: 9, topY: 25, finer: 2 },
  },
  npLogRaft: {
    file: 'np-log-raft.png',
    width: 86,
    deckLeft: 2,
    topY: 25,
    finer: 2,
    crew: 2,
    hits: 6,
    breaks: 5,
    raceSpeed: 2.2,
    // its bow as near Balaha as he leaves room for, and its crew toward it, past the thatch: they are
    // seen on open water as they gather to leap
    bowOver: 62,
    seats: [0.41, 0.87],
    fallsBack: true,
    astern: ASTERN,
  },
  npLogRaftBreak: {
    file: 'np-log-raft-break.png',
    ...{ width: 86, deckLeft: 6, topY: 25, finer: 2, astern: ASTERN },
  },
  npLogRaftWreck: {
    file: 'np-log-raft-wreck.png',
    ...{ width: 86, deckLeft: 12, topY: 25, finer: 2, astern: ASTERN },
  },
};
