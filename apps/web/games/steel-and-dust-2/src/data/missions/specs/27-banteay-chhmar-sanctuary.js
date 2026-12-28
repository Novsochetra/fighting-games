import { gridOf } from './27-banteay-chhmar-grid.js';
import { SANCTUARY_DRESS, SANCTUARY_LIGHTS } from './27-banteay-chhmar-sanctuary-dress.js';

const { at, floors } = gridOf(12);

const TERRACE = 32;
const PEDESTAL = 48;

export const SUN_SANCTUARY = {
  boss: 'hiveTitan',
  label: 'The Sanctuary of the Sun',
  scene: 'sanctuary',
  tiles: 'bc-sanct',
  ambience: {},
  ground: floors({ from: TERRACE, to: 384 }, []),
  platforms: [
    // blocks of a fallen tower, a way up among the giant's roots
    { at: at(-20), width: 64, top: TERRACE + 38, kind: 'bcSunBlocks64' },
    { at: at(1), width: 32, top: PEDESTAL, kind: 'bcGongPlinth32' },
    { at: at(14), width: 32, top: PEDESTAL, kind: 'bcGongPlinth32' },
  ],
  // the Hive Titan's place and the two gongs he fears, drawn with him
  faceHome: { at: 196, gongs: [at(1) + 16, at(14) + 16] },
  dress: SANCTUARY_DRESS,
  lights: SANCTUARY_LIGHTS,
};
