import { songOf } from './song.js';

// the road through a city older than Angkor, in the order he walks it. All of them stand on D, as the
// songs of the first road do
export const SAMBOR_PREI_KUK_SCORE = {
  // tall trees in a dry wind: the bent harp of the temple walls walks with a bird's flute and hollow
  // wood, then the bamboo bars run round its tune as in a hunt
  forest: songOf('spk-forest', { bpm: 112 }),
  // water like glass: a ferryman's song on the long lute, given back by the small gongs, then canoes
  // from both ends and the drums of a boat race
  raft: songOf('spk-raft', { bpm: 126 }),
  // the royal road: bamboo bars roll long notes as for a king while the large gongs step under them,
  // then the procession is a chhaiyam, its hand drums joking with each other
  moat: songOf('spk-moat', { bpm: 100 }),
  // one rim calls on the floor zither and the other calls back; in a fight a fiddle rides a gallop
  ravine: songOf('spk-ravine', { bpm: 132 }),
  // the macaques' own house: the low bamboo bars hop as the monkeys of the masked dance do
  fig: songOf('spk-fig', { bpm: 116 }),
  // the raiders' tunnels: picks on brick and a work song on the lute's lowest string
  dig: songOf('spk-dig', { bpm: 92 }),
  // the last stand by the hoist: the whole song climbs, a step every two bars
  gallery: songOf('spk-gallery', { bpm: 136 }),
  // two stone lions breathe in their sleep
  terrace: songOf('spk-terrace', { bpm: 84, layers: ['walk', 'fight'] }),
  // one gong circle growls on the left and the other snaps back on the right, until they hunt as one
  boss: songOf('spk-singha', { bpm: 148 }),
  // the forest's tune at rest, and the bird, the ferryman and the king's bars come to say goodbye
  peace: songOf('spk-rest', { bpm: 84, layers: ['walk'] }),
};
