import { FX_COLORS } from '../../art/fx-colors.js';
import { clamp } from '../../lib/math.js';
import { addDust } from '../fx/particles.js';

// a hanging deck (`swings`: true, or how many times as far it gives) dips under whatever comes down
// on it, swings aside from the end that was struck, and is back over these ticks
export const SWING_TICKS = 24;
const ASIDE = 0.7;
const TURNS = 1.25;
// what a body that lands weighs (a hero on his feet, a raider, either of them knocked flat), and a
// heavy blow
const WEIGHT = { hero: 1, raider: 2, body: 3, blow: 2 };
// a blow that holds its two still for so many ticks goes through the planks as well
const HEAVY = 8;

export function strikeDeck(game, ride, { x, by: weight }) {
  if (!ride.swings) {
    return;
  }

  const by = weight * Number(ride.swings);
  const { x: left, width } = ride.carrier;
  const still = !ride.swing || ride.swing.time > SWING_TICKS / 3;
  if (still || by >= ride.swing.by) {
    ride.swing = { time: 0, by, side: x < left + width / 2 ? -1 : 1 };
  }

  if (weight > 1) {
    addDust(game, { x, y: ride.to.floor + 9, count: weight * 2, color: FX_COLORS.dust });
    game.io.sfx('creak');
  }
}

const weightOf = (fighter) => {
  if (fighter.state === 'ko' || fighter.state === 'down') {
    return WEIGHT.body;
  }

  return fighter.side === 'player' ? WEIGHT.hero : WEIGHT.raider;
};

// whoever was in the air a tick ago and is no more has come down on the planks
function feelLandings(game, ride) {
  const down = (ride.aloft ?? []).filter((one) => !one.airborne && game.fighters.includes(one));
  down.forEach((one) => strikeDeck(game, ride, { x: one.x, by: weightOf(one) }));
  ride.aloft = game.fighters.filter(({ airborne }) => airborne);
}

const isStruckHard = ({ airborne, hitShake, hitstop }) =>
  !airborne && hitShake >= HEAVY && hitstop >= hitShake - 1;

function feelBlows(game, ride) {
  const struck = game.fighters.find(isStruckHard);
  if (struck) {
    strikeDeck(game, ride, { x: struck.x, by: WEIGHT.blow });
  }
}

// it hangs lower at the end that more of the weight is at, and gets there slowly
const LEANS = 0.9;
const LEANS_MOST = 3;
const SETTLES = 0.07;

function lean(game, ride) {
  const { x, width } = ride.carrier;
  const half = width / 2;
  const aboard = game.fighters.filter((fighter) => fighter.side === 'player' || fighter.onRide);
  const standing = aboard.filter((fighter) => !fighter.airborne && !fighter.away);
  const pull = standing.reduce(
    (sum, fighter) => sum + (weightOf(fighter) * (x + half - fighter.x)) / half,
    0,
  );
  const towards = clamp(pull * LEANS, -LEANS_MOST, LEANS_MOST);

  ride.leans = (ride.leans ?? 0) + (towards - (ride.leans ?? 0)) * SETTLES;
}

export function stepSwing(game, ride) {
  if (!ride.swings) {
    return;
  }

  if (ride.swing) {
    ride.swing.time++;
  }

  lean(game, ride);

  feelLandings(game, ride);
  feelBlows(game, ride);
}

// it is level again by the time it sets the heroes down
const LEVELS = 24;

const leaning = ({ leans = 0, length = Infinity, time = 0 }) =>
  leans * clamp((length - time) / LEVELS, 0, 1);

// how far the left end of the deck is under its middle: down where it was struck, up and down again
export function tiltOf(ride) {
  const leans = leaning(ride);
  const { swing } = ride;
  if (!swing || swing.time >= SWING_TICKS) {
    return leans;
  }

  const { time, by, side } = swing;
  const share = time / SWING_TICKS;

  return leans - side * by * (1 - share) * Math.cos(share * Math.PI * 2 * TURNS);
}

export function swingOf({ swing }) {
  if (!swing || swing.time >= SWING_TICKS) {
    return { dip: 0, aside: 0 };
  }

  const { time, by, side } = swing;
  const left = 1 - time / SWING_TICKS;
  const turn = (time / SWING_TICKS) * Math.PI * 2 * TURNS;

  return {
    dip: Math.round(by * left * Math.cos(turn)),
    aside: Math.round(side * by * ASIDE * left * Math.sin(turn)),
  };
}
