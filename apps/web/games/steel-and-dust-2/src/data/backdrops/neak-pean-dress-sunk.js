import { playing, still } from './neak-pean-dress-make.js';

// what lies, grows and rises under the clear water of any zone, drawn by np_water_sunk.py
export const NEAK_PEAN_SUNK_DRESS = {
  ...still(`np-sunk-drum np-sunk-drum-tipped np-sunk-finial np-sunk-lintel np-sunk-jar
    np-sunk-blocks np-sunk-trunk`),
  ...playing('np-weed-a np-weed-b np-weed-c', 4, 19),
  ...playing('np-stems-low', 4, 26),
  ...playing('np-bubbles', 8, 7),
};
