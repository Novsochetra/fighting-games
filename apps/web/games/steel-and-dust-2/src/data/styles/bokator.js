import { BOKATOR_BARE_HANDS } from './bokator-bare-hands.js';
import { BOKATOR_TECHNIQUES } from './techniques/bokator.js';

// close and hard: fists, knees and kicks that land heavy; with a weapon in hand his finishers send a
// golden lion pouncing, and bare-handed only Lion's Pounce does
export const BOKATOR_STYLE = {
  name: "Lion's Way",
  summary:
    "Quick fists, knees and kicks that land heavy. Lion's Pounce sends a golden lion at the raiders.",
  tempo: { startup: 0.95, recovery: 0.9, damage: 1.1, hitstop: 1 },
  moves: {
    L4: { lions: 1 },
    DA: { lions: 1 },
    K3: { lions: 1 },
    C2: { lions: 2 },
  },
  ownMoves: { fists: BOKATOR_BARE_HANDS },
  techniques: BOKATOR_TECHNIQUES,
};
