import { plays } from './preah-khan-wall-life.js';

export const LEFT_PIECES = {
  'painted-long': { file: 'wall/painted-long' },
  'painted-closed': { file: 'wall/painted-closed' },
  'painted-crown': { file: 'wall/painted-crown' },
  // the landing over the sluice, the stair, the yard
  'painted-west': { file: 'wall/painted-west' },
  'painted-lamps': plays('wall/painted-lamps', [0, 1, 2], 7),
  // the stone behind the sledge's curl, in the load's shadow
  'painted-behind': { file: 'wall/painted-behind' },
  // four blocks and the other half of the crown on a sledge, on their way out
  'hide-sledge': { file: 'wall/painted-sledge', sink: 1 },
};

// `walk` is the picture's row the feet stand on
export const LEFT_DECKS = {
  pkOldLedge: { file: 'wall/painted-ledge', walk: 0 },
};
