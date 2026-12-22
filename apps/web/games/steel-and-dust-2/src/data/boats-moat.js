// Sambor Prei Kuk's crossing of its old moat: two rafts hauled over on one rope, and the raiders'
// canoes that paddle after them, none churning up the water as it goes or as it sinks (`calm`). While
// raiders are on a raft or alongside, the rafts keep only a share of their pace (`laden`), so a long
// fight is still fought under way; with nobody to fight, before the first and after the last, they
// make `hauled` times it
const raft = (file, topY) => ({
  file,
  width: 104,
  deckLeft: 15,
  topY,
  calm: true,
  laden: 0.22,
  hauled: 2.4,
});

const canoe = (file) => ({ file, width: 72, deckLeft: 10, topY: 21 });

export const MOAT_BOATS = {
  spRaft: raft('sp-raft.png', 19),
  spBrickRaft: raft('sp-brick-raft.png', 25),
  // it brings in all of a wave that is due from its side and has room in it (`crew`), and is alone
  // there until it is gone (`alone`), or two long hulls lie over one another. Its men stand `inside`,
  // its deck under its gunwale
  spCanoe: {
    ...canoe('sp-canoe.png'),
    speed: 1.9,
    calm: true,
    crew: 3,
    alone: true,
    inside: true,
  },
  spCanoeEmpty: canoe('sp-canoe-empty.png'),
  spCanoeWreck: canoe('sp-canoe-wreck.png'),
};
