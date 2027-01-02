import { ULT_FULL } from '../../../../../src/config.js';
import { END } from '../../../../../src/data/enemies/siege-brute-beats.js';
import { beat } from '../../fight/play-scene.js';

const beatenAt = (at) => ({ then: [[at, beat]], ticks: at + END.told + 60 });
const fillUlt = (game) => (game.ultMeter = ULT_FULL);

export const END_SCENES = {
  name: 'Start, end and heroes',
  scenes: [
    { id: 'entrance', name: 'He comes down from the sky', entrance: true, ticks: 210 },
    {
      ...{ id: 'entrance-under', name: 'Hero stands where he comes down' },
      ...{ entrance: true, hero: 238, ticks: 210 },
    },
    {
      ...{ id: 'end', name: 'Beaten: lamps go out, he falls', move: 'siegeStand' },
      ...beatenAt(10),
    },
    {
      ...{ id: 'end-left', name: 'Beaten at the left end', move: 'siegeStand' },
      ...{ hero: 60, from: 130, ...beatenAt(2) },
    },
    {
      ...{ id: 'end-right', name: 'Beaten at the right end', move: 'siegeStand' },
      ...{ hero: 240, from: 320, ...beatenAt(2) },
    },
    { id: 'end-air', name: 'Beaten high in the air', move: 'siegeCrush', ...beatenAt(30) },
    { id: 'end-falling', name: 'Beaten as he falls', move: 'siegeCrush', ...beatenAt(80) },
    {
      ...{ id: 'end-run', name: 'Beaten as he runs', move: 'siegeCharge' },
      ...{ hero: 60, from: 320, ...beatenAt(64) },
    },
    { id: 'end-bombs', name: 'Beaten with bombs in the air', move: 'siegeBombs', ...beatenAt(50) },
    { id: 'end-hot', name: 'Beaten as he kneels', move: 'siegeOverheated', ...beatenAt(60) },
    {
      ...{ id: 'hero-falls', name: 'The hero is beaten', move: 'siegeHammer', ticks: 200 },
      ...{ hero: 210, from: 290, mortal: true },
      ready: (game) => Object.assign(game.player, { hp: 4 }),
    },
    {
      ...{ id: 'hero-ultimate', name: 'Hero lets his ultimate go on him', move: 'siegeStand' },
      ...{ hero: 240, from: 300, ticks: 260, ready: fillUlt, keys: [['ult', 6]] },
    },
  ],
};
