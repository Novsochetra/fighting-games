import { songOf } from './song.js';

// a king's road, red and straight, in the hot afternoon: the shawm sings and the band walks beside it, and three
// times it stops dead and shouts the Garuda's two wingbeats
const road = songOf('pk-road', { bpm: 110 });

// a dry royal lake as wide as the sky, crossed on a war elephant: trumpets hold one long note after another over
// the drums of a village procession, then the bamboo laughs and the elephant himself carries the Garuda's tune
const baray = songOf('pk-baray', { bpm: 130 });

// red stone at sunset and the Garudas who hold it up: the storyteller's lute and an electric guitar are one voice,
// and for four bars the whole band stops playing and builds
const wall = songOf('pk-wall', { bpm: 122 });

// roofs that came down into the water: a fiddle asks who broke this. Its tune is the Garuda's own, upside down, and one
// ray of light still stands in the split tower
const gallery = songOf('pk-gallery', { bpm: 86 });

// a raft on still water, and the low strings sing in a man's voice. Nobody fights on this water, so the song is only calm
const moat = songOf('pk-moat', { bpm: 98, layers: ['walk'] });

// he sits as stone: gongs and low brass call him, and a lone horn answers. Only calm too, for he comes down alone. The
// bars are half as long as they feel, so his own song, which waits for the end of one, comes in soon after he lands
const court = songOf('pk-court', { bpm: 164, layers: ['walk'] });

// the whole Garuda theme at last: he stands up in the dark, dives, turns into a storm and strikes once with his wing, and
// then the sun comes out in F major at half the pace
const boss = songOf('pk-boss', { bpm: 150 });

// the king at rest. The loot lies there ten seconds or so, so the Garuda's whole theme comes in its first four bars
const peace = songOf('pk-peace', { bpm: 90, layers: ['walk'] });

// one day on the way to the Garuda, in F major
export const PREAH_KHAN_SCORE = { road, baray, wall, gallery, moat, court, boss, peace };
