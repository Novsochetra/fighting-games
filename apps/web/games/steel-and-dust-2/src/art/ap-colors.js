import { HER_LIGHT } from './lure-colors.js';

const [rim, deep, jade, pale, heart] = HER_LIGHT;

// the Ap is the light the whole road has been walking toward (lure-colors.js); beaten, the last of it
// turns the gold of a lamp
export const AP_COLORS = {
  rim,
  deep,
  jade,
  pale,
  heart,
  white: '#ffffff',
  // what shines round her in her court goes to aqua: added onto blue-jade stone, jade would be emerald
  halo: ['#174c5a', '#3d8c98', '#8ccfca', '#d3f4e8'],
  // half beaten she shines a step nearer to jade, never as far as emerald
  turned: ['#17554f', '#37a08f', '#84dec6', '#d2fae6'],
  // which inks of her sheet change with her light: the shade in her hair stays blue and sinks, or it would be lost on
  // the blue-green court, and what shines in it goes to jade; of her face only the edge of it takes the light
  turnedInks: [
    ['#0e233b', '#0a2433'],
    ['#163450', '#0d3040'],
    ['#1e4463', '#103e50'],
    ['#295476', '#135260'],
    ['#346488', '#1a6a70'],
    ['#44789a', '#22897f'],
    ['#6ea0b5', '#37c199'],
    ['#9dc9d1', '#66e2b8'],
    ['#c5e4e9', '#b8f6de'],
    ['#4e7d8a', '#3f8c84'],
  ],
  // the dark line round her hair, as her sheet has it
  line: '#091326',
  // her face and hair with the light gone out of them
  unlit: '#14323c',
  // the line under a mark of light, so it holds on pale stone
  under: '#0b1c24',
  warmRim: '#c9782e',
  warm: '#f7b95c',
  warmHeart: '#fff0c2',
  firefly: '#d4e294',
  fireflyHalo: '#8a9a4e',
  // the motes that show the way she will come, from under her to its end
  motes: ['#7dbcb2', '#9acdc2', '#bbded5', '#d7e9e4'],
  mote: '#d7e9e4',
  stone: ['#a9bab4', '#6d847f', '#3b5356'],
  cane: ['#a89a66', '#6e6a44'],
  // no stone close behind her may be paler than this, or her face would be lost on it; as teal as her light,
  // which would go grey on it
  palest: '#6fa9a8',
};
