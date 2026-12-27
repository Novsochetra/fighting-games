import { BARAY } from './preah-khan-baray.js';
import { COURT } from './preah-khan-court.js';
import { GALLERY } from './preah-khan-gallery.js';
import { PREAH_KHAN_KITS } from './preah-khan-kits.js';
import { MOAT } from './preah-khan-moat.js';
import { ROAD } from './preah-khan-road.js';
import { SHARED_DRESS } from './preah-khan-shared-pieces.js';
import { WALL } from './preah-khan-wall.js';
import { PREAH_KHAN_FX } from './preah-khan-weather.js';

// each zone brings its own scene, pieces, decks, back walls' paintings, rides and light; the names of
// all of them stand in one table a kind, so a name is one picture's on the whole road
export const PREAH_KHAN_ZONES = {
  road: ROAD,
  baray: BARAY,
  wall: WALL,
  gallery: GALLERY,
  moat: MOAT,
  court: COURT,
};

const zones = Object.values(PREAH_KHAN_ZONES);
const tableOf = (kind) => Object.assign({}, ...zones.map((zone) => zone[kind]));
const listOf = (kind) => zones.flatMap((zone) => zone[kind] ?? []);

export const PREAH_KHAN = {
  folder: 'preah-khan',
  groundTop: 0,
  crossSection: false,
  layers: [],
  scenes: Object.fromEntries(
    Object.entries(PREAH_KHAN_ZONES).map(([name, zone]) => [name, zone.scene]),
  ),
  tileKits: PREAH_KHAN_KITS,
  backTextures: listOf('backTextures'),
  dress: { ...SHARED_DRESS, ...tableOf('dress') },
  decks: tableOf('decks'),
  rides: tableOf('rides'),
  fx: [...PREAH_KHAN_FX, ...listOf('fx')],
  // the hoist's stone over the wall, the plug of the gallery's roof, and the crane he strikes himself
  fallingBlocks: {
    hanger: 'painted-load',
    open: 'painted-hook',
    // the beam is on it only where it comes to lie
    blockLit: [[Infinity, 'painted-stone']],
    block: 'painted-block',
    shatter: 'roof-plug',
    chunks: 'roof-chunks',
    prop: 'hoist-loaded',
    propFallen: 'hoist-empty',
    propStone: 'crane-lintel',
    propStoneWet: 'crane-lintel-wet',
    propStoneShown: 'crane-lintel-shown',
  },
  // the lily moat's water; the baray is dry
  lake: true,
  poolRipples: true,
  ambient: [],
};
