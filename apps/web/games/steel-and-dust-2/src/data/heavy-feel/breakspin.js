// how Break Spin moves through a heavy: his sprite leans back `lean` pixels over `leanTicks` as he winds
// up (drawn only, so his reach is the same) and he lunges as he strikes (a move with a lunge of its
// own keeps it); `moves` tunes one move by id. A dancer hardly winds up: he turns straight into the kick
export const BREAKSPIN_HEAVY_FEEL = {
  lean: 2,
  leanTicks: 3,
  lunge: 2.4,
  afterimageEvery: 3,
  afterimageLife: 9,
  moves: {
    UK: { lunge: 0.8 },
    LLK: { lunge: 1 },
  },
};
