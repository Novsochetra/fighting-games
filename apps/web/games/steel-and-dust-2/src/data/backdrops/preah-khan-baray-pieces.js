import { BARAY_LIFE } from './preah-khan-baray-life.js';
import { BARAY_LIP } from './preah-khan-baray-lip.js';

export const BARAY_DRESS = {
  ...BARAY_LIP,
  ...BARAY_LIFE,
  'landing-stones': { file: 'baray/landing-stones', anchor: 'left' },
  'landing-walk': { file: 'baray/landing-walk', anchor: 'left' },
  'painted-join': { file: 'wall/painted-join', anchor: 'left' },
};

// `walk` is the picture's row the feet stand on
export const BARAY_DECKS = {
  pkStageEast: { file: 'baray/old-landing', walk: 0 },
};
