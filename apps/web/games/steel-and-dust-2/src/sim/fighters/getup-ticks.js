const GETUP_TICKS = 16;

// one who has a heavy board to raise is longer getting up
export const getupTicks = (fighter) => fighter.def?.getupTicks ?? GETUP_TICKS;
