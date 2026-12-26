// how Red Storm moves through a heavy: his sprite leans back `lean` pixels over `leanTicks` as he winds
// up (drawn only, so his reach is the same) and he lunges as he strikes (a move with a lunge of its
// own keeps it); `moves` tunes one move by id. The chain does the reaching, so his feet hardly move
export const REDSTORM_HEAVY_FEEL = {
  lean: 2,
  leanTicks: 4,
  lunge: 1.6,
  afterimageEvery: 3,
  afterimageLife: 9,
  moves: {
    UK: { lunge: 0.6 },
    LLK: { lunge: 0.8 },
    C1: { lunge: 0 },
    C2: { lunge: 0.8 },
  },
};
