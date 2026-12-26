import { GATE_TREE } from '../gallop-scenery.js';
import { air, frames, movers, row, HIDE_TELL } from './neak-pean-air-kit.js';
import { haze, litter, motes } from './neak-pean-air-life.js';

const LEFT_CROWN = [GATE_TREE - 116, GATE_TREE - 70];
const RIGHT_CROWN = [GATE_TREE + 62, GATE_TREE + 100];
const ON_THE_BANK = row(3);

// a leaf now and then from the old fig on the landing, and the dust in the day that falls into its gate
const LANDING = [
  movers('road', motes(GATE_TREE - 64, [118, 144], { count: 4, wide: 26 })),
  movers(
    'over',
    litter(LEFT_CROWN, [84, ON_THE_BANK], { kind: 'turn-fig', count: 2, start: 40 }),
    litter(RIGHT_CROWN, [84, ON_THE_BANK], { kind: 'turn-fig', count: 2, start: 420 }),
  ),
];

// what lives in and on the water goes by with it while the raft runs, so it is the crossing's own
// (data/gallop-passers.js, render/scene/gallop/), not the air's; the ripples and the sun's road are in
// neak-pean-life-lake.js
export const GALLOP_AIR = {
  ...air([movers('back', haze(101, { parallax: 0.02, speed: 0.03 })), ...LANDING, HIDE_TELL]),
  fx: ['gallop-lanes', ...frames('air-turn-fig', 6)],
};
