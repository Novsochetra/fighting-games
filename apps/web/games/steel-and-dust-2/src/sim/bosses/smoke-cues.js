import { activeEnd } from '../../data/moves/define-move.js';
import { creepSmoke, throwSmokePot } from '../hazards/smoke-pots.js';

export const SMOKE_CUES = [
  [(move, time) => Boolean(move.smokePot) && time === move.startup, throwSmokePot],
  [
    (move, time) => Boolean(move.creep) && time >= move.startup && time < activeEnd(move),
    creepSmoke,
  ],
];
