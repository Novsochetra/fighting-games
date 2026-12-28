import { songOf } from './song.js';

// a gold and windless morning, and the temple far out on the lake: a two-string fiddle sings two quick
// notes and then a wave, over a harp that is never still, as the water is not
const edge = songOf('np-edge', { bpm: 102 });

// the white horse draws the raft over the lake, and every beat is cut in three and is one stride of his: a
// bamboo flute takes the tune of the shore and lets it fly, over his hooves on the frame drum
const gallop = songOf('np-gallop', { bpm: 112 });

// a broken road of old stone, gone over from stone to stone: bamboo bars and the long lute hop the tune in
// leaps of three, three and two, over a slow heavy beat of today
const causeway = songOf('np-causeway', { bpm: 94 });

// holy water runs out of stone animals into pool after pool, and one tune goes with it from player to player:
// the fiddle, the flute, a cello far down, and at the last pool all of them. The beat never stops, as the water
const pools = songOf('np-pools', { bpm: 118 });

// a drowned hall with a great bell: the temple oboe sings the tune of the shore as it looks from under the
// water, and in a fight the drums run at twice its pace, as the water does in the drain
const conduit = songOf('np-conduit', { bpm: 84 });

// noon, and the temple is here: the tune of the shore at half its pace, on the gong circle, with everyone met
// on the road behind it. The boss comes almost at once, so its best is in its first bars and it has no
// third layer, which nobody would hear
const island = songOf('np-island', { bpm: 96, layers: ['walk', 'fight'] });

// a machine in a naga's skin that drinks the holy water: it plays the tune of the shore on bronze, limping in
// fives where people count in fours, and the harp is gone. Half way the fiddle takes the tune back, and the water
const falseNaga = songOf('np-falsenaga', { bpm: 156 });

// the water runs again: the tune of the shore, slow and warm. Only a few bars of it are heard, so its first four
// are whole
const rest = songOf('np-rest', { bpm: 76, layers: ['walk'] });

export const NEAK_PEAN_SCORE = {
  edge,
  gallop,
  causeway,
  pools,
  conduit,
  island,
  boss: falseNaga,
  peace: rest,
};
