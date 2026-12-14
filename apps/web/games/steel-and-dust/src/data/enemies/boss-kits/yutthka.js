import { COLOSSUS_KIT } from './colossus.js';

// the Anchor Chief fights in the Rust Colossus's body until his own moves are made, but never with
// its stone: no boulders lobbed, no rockfall
export const YUTTHKA_KIT = {
  ...COLOSSUS_KIT,
  skills: COLOSSUS_KIT.skills.filter((skill) => skill.move !== 'boulderLob'),
  ultimate: null,
};
