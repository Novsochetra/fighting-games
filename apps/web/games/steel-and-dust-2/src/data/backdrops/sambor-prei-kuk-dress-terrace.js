import { ON_SHADOW, animated, beats } from './sambor-prei-kuk-dress-kit.js';

// between the lions nothing but short breaks of shade lies there, so the walk line runs on lit
const ON_LIP = { sink: 1 };
const CLEAR_OF_LIP = { sink: 2 };

// the Lion Terrace's own pieces (concepts/stages/sambor-prei-kuk/scripts/sp_zone_terrace.py)
export const TERRACE_PIECES = {
  'te-face': {},
  'te-gateway': {},
  'te-lion-plinth': {},
  'te-lion-plinth-b': {},
  'te-joss': CLEAR_OF_LIP,
  'te-offering': CLEAR_OF_LIP,
  'te-garland-stone': CLEAR_OF_LIP,
  'te-altar': ON_SHADOW,
  'te-rope-coil': ON_LIP,
  'te-crowbar': ON_LIP,
  'te-straw': ON_LIP,
  'te-heave': { sink: 4 },
  'te-heave-b': { sink: 4 },
  'te-seedling': { sink: 1 },
  'te-stubs': { sink: 1 },
  'te-shade-28': ON_SHADOW,
  // it hangs and flaps, and streams out flat (the later half) once the fight turns
  'te-cloth': animated(beats('te-cloth', '01234567'), 6, { wind: 'turned' }),
  // it stretches, looks behind it, preens its breast and flicks its tail
  'te-hornbill': animated(beats('te-hornbill', '000001100000222220000303300044000'), 12),
  // it rests, cocks its head, looks behind it and pecks at the coping
  'te-dove': animated(beats('te-dove', '00000110000222200003030330000110'), 11),
};
