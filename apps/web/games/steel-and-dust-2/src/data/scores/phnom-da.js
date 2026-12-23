import { songOf } from './song.js';

// a song for each zone, by its `scene`, one for the boss and one for the loot after him. All of them
// stand on D, so the road runs from one to the next without a jolt
export const PHNOM_DA_SCORE = {
  // open water and morning light: a flute over a zither, then the drums and the bamboo
  fields: songOf('fields', { bpm: 108 }),
  // the ferry and the coming rain: a bowed string over a lute that rows in threes, at the pace of the
  // fields, so one runs into the other
  canal: songOf('canal', { bpm: 108 }),
  // people live here: a dance on bamboo bars and wooden clappers, and it breaks into a run
  village: songOf('village', { bpm: 118 }),
  // red rock in the worst of the storm: the gong circles of Khmer temple music, the large one walking
  // the tune and the small one running round it, a march under a fiddle that grieves
  cut: songOf('cut', { bpm: 124 }),
  // under the hill almost nothing, and all of it far away. In a fight the drums come from every side
  cave: songOf('cave', { bpm: 96 }),
  // the rain ends and the hill opens: the flute of the fields is back and every phrase climbs
  terraces: songOf('terraces', { bpm: 120 }),
  // before the giant turns round: his steps, and a string that calls him
  court: songOf('court', { bpm: 100, layers: ['walk', 'fight'] }),
  // the whole temple band, as it plays when giants dance
  boss: songOf('boss', { bpm: 138 }),
  // the giant is down and the sun is on the water: the tune of the fields again, at rest
  peace: songOf('peace', { bpm: 88, layers: ['walk'] }),
};
