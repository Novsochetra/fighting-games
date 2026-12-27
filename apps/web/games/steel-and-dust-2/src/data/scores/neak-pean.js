import { songOf } from './song.js';

// from a gold morning to noon, and from the old instruments to today's. The healing spring has one tune:
// the drain hears only its first notes, the machine shouts it down, and the peace after him plays it
// from end to end
export const NEAK_PEAN_SCORE = {
  // a fighter's whole life on one road: he walks alone, the band finds him, one bar has only his heart in
  // it, and then he makes his last stand
  edge: songOf('np-edge', { bpm: 148, bars: 24 }),
  // the white horse at a run: bamboo bars roll a tune made to be shouted, over hooves and clapping hands
  gallop: songOf('np-gallop', { bpm: 152 }),
  // a romvong, the round dance: the long lute and an organ tell each other jokes, then a surf guitar
  // joins in
  causeway: songOf('np-causeway', { bpm: 112 }),
  // the four stone heads sing in turn, each from its own side: the elephant on a horn, the horse on the
  // fiddle, the lion on the shawm, the man on the flute
  pools: songOf('np-pools', { bpm: 88 }),
  // drops in an echo, a gong and the wall that answers it, and under them something that counts to
  // sixteen
  conduit: songOf('np-conduit', { bpm: 124 }),
  // noon, voices, nobody there; the bar before the last belongs to what lies under the water
  island: songOf('np-island', { bpm: 75, layers: ['walk', 'fight'] }),
  // a machine with one riff against a temple band, and at the worst of it the spring's tune on brass
  boss: songOf('np-naga', { bpm: 150 }),
  // the water runs again
  peace: songOf('np-rest', { bpm: 84, layers: ['walk'] }),
};
