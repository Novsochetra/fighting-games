// how Night Viper moves through a heavy: her sprite leans back `lean` pixels over `leanTicks` as she
// winds up (drawn only, so her reach is the same) and she lunges as she strikes (a move with a lunge
// of its own keeps it); `moves` tunes one move by id. Her swords are short, so her feet do the work
export const NIGHTVIPER_HEAVY_FEEL = {
  lean: 2,
  leanTicks: 3,
  lunge: 2.4,
  afterimageEvery: 3,
  afterimageLife: 9,
  moves: {
    UK: { lunge: 0.6 },
    LLK: { lunge: 0.8 },
    C2: { lunge: 1 },
  },
};
