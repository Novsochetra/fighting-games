import { songOf } from './song.js';

// one day in the drowned temple, from a wet morning to the blue hour. The naga of the road has a tune of
// seven notes and the Ap a lullaby, and the songs hand the two on from zone to zone
export const BENG_MEALEA_SCORE = {
  // the morning after rain on a stone road over deep water: rolled bamboo bars sing a tune that winds as
  // the naga does, and in a fight the bars and the small gong circle weave one line between them
  causeway: songOf('bm-causeway', { bpm: 116 }),
  // one raft on one rope: a flute with wide leaps over a harp that swells as the water does
  crossing: songOf('bm-crossing', { bpm: 104 }),
  // the raiders' new boards run over the temple's old floor, so the tune runs over itself: high on the
  // zither, and half a bar later low on the large bars
  field: songOf('bm-field', { bpm: 120 }),
  // he runs along the ridge in the last gold of the day: the naga's tune at half its pace, over drums at
  // a run
  roofs: songOf('bm-roofs', { bpm: 160 }),
  // blue dark, a drip, and round the corner the ends of a lullaby
  passages: songOf('bm-passages', { bpm: 88 }),
  // the lullaby from end to end, at the pace of the passages, while nobody is there yet
  sanctuary: songOf('bm-sanctuary', { bpm: 88, layers: ['walk', 'fight'] }),
  // the lullaby awake: the same chords at a chase, and one bar in which her light goes out
  boss: songOf('bm-ap', { bpm: 144 }),
  // her light has turned warm: the naga's tune, and then the lullaby over kinder chords
  peace: songOf('bm-rest', { bpm: 80, layers: ['walk'] }),
};
