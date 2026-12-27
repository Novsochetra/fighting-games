import { GALLOP_BEATS } from '../../gallop-run.js';
import { boatIn } from '../ambushes.js';
import { GALLOP_DRESS } from './25-neak-pean-gallop-dress.js';
import { gridOf } from './25-neak-pean-grid.js';

const { at, floors } = gridOf(8);

const LAKE = [at(6), at(89)];
const LAKE_LEVEL = -12;

// a wave comes as the raft sails up to the beat it is fought in, wherever the hero stands on it
const inBeat = (wave) => LAKE[0] + GALLOP_BEATS.find((beat) => beat.wave === wave).to - 4;

// a chase from astern; then the diver climbs up out of the water at the bow (sim/gallop/climbers.js)
// while a raft comes on along the far side; then two let themselves down on the thatch out of a
// drowned tree (sim/gallop/perched.js), and both ends at once
const WAVES = [
  { ...boatIn(['poler', 'oarsman', 'poler']), from: 'left' },
  boatIn(['diver', 'prow', 'sling', 'poler']),
  boatIn(['diver', 'poler', 'oarsman', 'prow']),
].map((wave, i) => ({ ...wave, at: inBeat(i) }));

// up over what is left of an old landing (`gl-walk`) on the way from the jetty to the bank
const GROUND = [
  [-18, 8],
  [-17, 16],
  [-13, 8],
  [-12, 0],
];

// Balaha's raft over the lake: one deck carries the heroes from the jetty to the island's landing
export const THE_GALLOP = {
  label: 'The Gallop',
  scene: 'gallop',
  screens: 4,
  tiles: 'np-dyke',
  materials: [[LAKE[1], at(120), 'np-causeway']],
  ambience: { water: 0.45, calls: { creak: 12 } },
  ground: floors({ from: 0, to: 1536 }, GROUND),
  lake: LAKE,
  wash: 'jade',
  // its birds fly in the scene's own air, as those of the zones round it do
  egrets: false,
  flood: {
    levels: [LAKE_LEVEL, LAKE_LEVEL, LAKE_LEVEL, LAKE_LEVEL],
    look: 'gallop',
    glints: 'glints',
  },
  gallop: GALLOP_BEATS,
  boats: ['npRaft'],
  raiderBoat: ['npBuffaloRaft', 'npLogRaft'],
  dress: GALLOP_DRESS,
  waves: WAVES,
};
