import { playArrival } from './ap-arrival.js';
import { playFalseLights } from './ap-false-lights.js';
import { playKindle } from './ap-kindle.js';
import { playLash } from './ap-lash.js';
import { playStones } from './ap-stones.js';
import { playSwoop } from './ap-swoop.js';
import { hangDazed, hangOnThorns } from './ap-thorns.js';
import { playTurning } from './ap-turns.js';
import { playWisps } from './ap-wisps.js';

const BEATS = {
  arrival: playArrival,
  swoop: playSwoop,
  lash: playLash,
  wisps: playWisps,
  kindle: playKindle,
  stones: playStones,
  falseLights: playFalseLights,
  caught: hangOnThorns,
  found: hangDazed,
  turns: playTurning,
};

export const AP_CUES = [
  [
    (move) => Boolean(move.beats),
    (game, boss, move, time) => BEATS[move.beats](game, boss, move, time),
  ],
];
