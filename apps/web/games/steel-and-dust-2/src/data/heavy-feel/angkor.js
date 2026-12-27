// how the Angkor Warrior moves through a heavy: he draws back deep (drawn only, so his reach is the
// same) and steps in firmly as he strikes (a move with a lunge of its own keeps it); `moves` tunes
// one move by id. The shadows he leaves are in his own trail (data/fight-trails/); `afterimageEvery`
// still times his strides
export const ANGKOR_HEAVY_FEEL = {
  lean: 4,
  leanTicks: 5,
  lunge: 1.8,
  afterimageEvery: 3,
  afterimageLife: 14,
  moves: {
    UK: { lunge: 0.5 },
    LLK: { lunge: 0.6 },
    C2: { lunge: 0.9 },
  },
};
