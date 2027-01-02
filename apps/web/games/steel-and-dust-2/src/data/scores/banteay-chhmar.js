import { songOf } from './song.js';

// a wide good day over a dry lake: the bamboo sings of the sun, one long note that the tune climbs from and lies
// down on again, over the drum of a circle dance. Twice everybody stops and the village beats its pots
const baray = songOf('bc-baray', { bpm: 106 });

// a stone road between two nagas, and the temple is here, in a thinner light: the gongs sing with strings under them,
// and the low bamboo goes up and down as a naga's body does. Every second time the sun's note is not there
const causeway = songOf('bc-causeway', { bpm: 114 });

// a war boat of stone rows him over by itself, three to a beat: the fiddle sings low, and thumb bells high above sing it
// back upside down, as the water shows the towers. The sun's note is only there, in the mirror
const moat = songOf('bc-moat', { bpm: 82 });

// candles under a wall whose soldiers step out: every phrase begins with a hole where the sun's note was, a lone flute
// comes in after it, and low strings and gongs answer in the hole. Then the wall sings with him, and marches
const gallery = songOf('bc-gallery', { bpm: 128 });

// lamps at ten in the morning, and thieves who saw a temple into numbered stones: a work song on a lute, and everybody
// knocks the village's call. When a clay flute joins, it is a song of the people who built this
const yard = songOf('bc-yard', { bpm: 134 });

// stars in the morning over the fallen middle of the temple: only the bones of the sun's song are left, slow, on a
// zither. When he fights, the drums run at twice its pace, as a heart does, and the song does not hurry
const heart = songOf('bc-heart', { bpm: 74 });

// a black disc over the carved suns, and nobody here: the village's call on great gongs, and the village far away answers.
// Only calm, for he comes down alone. The bars are half as long as they feel, so his own song comes in soon after him
const sanctuary = songOf('bc-sanctuary', { bpm: 140, layers: ['walk'] });

// a machine from no temple turns in threes, and where the sun's note was there is only iron. Strings stand up against him,
// everybody beats the call, he lets go, and the first morning's song comes back whole, the sun's note on top
const boss = songOf('bc-boss', { bpm: 152 });

// the sun is whole again. The loot lies there ten seconds at most, so the whole song of the sun comes in two bars, and in the
// third it climbs to a high MI; then everybody he met on the road sings it with him
const peace = songOf('bc-peace', { bpm: 78, layers: ['walk'] });

export const BANTEAY_CHHMAR_SCORE = {
  baray,
  causeway,
  moat,
  gallery,
  yard,
  heart,
  sanctuary,
  boss,
  peace,
};
