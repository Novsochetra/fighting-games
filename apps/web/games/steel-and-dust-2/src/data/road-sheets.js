import { FALSE_NAGA_FX_SPRITES } from './false-naga-fx-sprites.js';
import { GALLOP_BOATS } from './gallop-boats.js';
import { NEAK_PEAN_SPRITES } from './neak-pean-sprites.js';

// the sheets that one road alone draws, by its theme and of every kind (effects, props, boats, lake):
// the other roads need not hold them. A door is none of these, as the next road starts at it
export const ROAD_SHEETS = {
  neakPean: [
    ...Object.keys(NEAK_PEAN_SPRITES),
    ...Object.keys(GALLOP_BOATS),
    ...Object.keys(FALSE_NAGA_FX_SPRITES),
    ...['jadeSplash', 'npKnife', 'npReed'],
  ],
};
