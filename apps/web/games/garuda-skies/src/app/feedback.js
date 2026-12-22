import { clamp } from '../lib/scalar.js';
import { lengthOf } from '../lib/vectors.js';
import { offsetBetween } from '../lib/wrapped.js';
import { spotOf } from '../sim/jet.js';

const SOUND_SPEED = 1500;

const RUMBLES = {
  fire: [{ ms: 130, strong: 0.5, weak: 0.7 }],
  burner: [{ ms: 220, strong: 0.7, weak: 0.3 }],
  hurt: [{ ms: 120, strong: 0.9, weak: 0.6 }],
  down: [{ ms: 600, strong: 1, weak: 1 }],
  score: [{ ms: 160, strong: 0.4, weak: 0.9 }],
  near: [{ ms: 260, strong: 0.7, weak: 0.4 }],
};

const loudnessAt = (distance) => clamp(700 / (distance + 350), 0, 1) ** 1.3;

const mine = (hears) => (flight, event) => {
  if (event.seat === flight.you) {
    hears(flight, event);
  }
};

function hearStrike(flight, { missile }) {
  const distance = flight.distanceTo(missile.spot);
  const volume = clamp(900 / (distance + 500), 0.1, 1);
  flight.play('blast', { volume, delay: Math.min(2.2, distance / SOUND_SPEED) });
  flight.shake(clamp(900 / (distance + 250), 0, 1.8));
  if (distance < 500) {
    flight.rumble(RUMBLES.near);
  }
}

function hearDown(flight, { seat, by, spot }) {
  const { you, hud } = flight;
  flight.play('blast', { volume: loudnessAt(flight.distanceTo(spot)) });
  hud.tellFall(seat, flight.seatOf(by));

  if (seat === you) {
    flight.play('downed');
    flight.shake(2.4);
    flight.rumble(RUMBLES.down);
  } else if (by === you.id) {
    flight.play('victory', { delay: 0.12 });
    flight.rumble(RUMBLES.score);
  }
}

const REACTIONS = {
  strike: hearStrike,
  down: hearDown,

  launch: (flight, { seat, missile }) => {
    const isYou = seat === flight.you;
    flight.play('launch', { volume: isYou ? 1 : loudnessAt(flight.distanceTo(missile.spot)) });
    if (isYou) {
      flight.shake(0.5);
      flight.rumble(RUMBLES.fire);
      flight.watchMissile();
    }
  },

  round: (flight, { seat, round }) => {
    const isYou = seat === flight.you;
    flight.play('gun', { volume: isYou ? 0.6 : loudnessAt(flight.distanceTo(spotOf(seat.jet))) });
    if (isYou && round.isHit) {
      flight.play('hit');
      flight.hud.markHit();
    }
  },

  farRound: (flight, { seat }) =>
    flight.play('gun', { volume: loudnessAt(flight.distanceTo(spotOf(seat.jet))) }),

  hurt: mine((flight, { weapon }) => {
    flight.play('hurt', { volume: weapon === 'gun' ? 0.6 : 1 });
    flight.shake(weapon === 'gun' ? 0.35 : 1.6);
    flight.rumble(RUMBLES.hurt);
    flight.hud.markHurt(weapon === 'gun' ? 0.45 : 1);
  }),

  roll: (flight, { seat }) => {
    if (seat === flight.you) {
      flight.play('roll');
    }
  },

  burner: mine((flight) => {
    flight.play('burner');
    flight.shake(0.7);
    flight.rumble(RUMBLES.burner);
  }),

  locked: mine((flight) => flight.play('lockOn')),

  dodged: mine((flight) => {
    flight.play('dodged');
    flight.hud.say('Dodged!', 'teal');
  }),

  back: mine((flight) => flight.cameras.restart()),

  start: (flight) => {
    flight.play('go');
    flight.hud.say('Fight!', 'gold');
  },

  over: (flight) => flight.play('stamp'),
};

export const react = (flight, event) => REACTIONS[event.type]?.(flight, event);

export function passingNear(you, seats) {
  const gaps = seats
    .filter((seat) => seat !== you && seat.alive)
    .map((seat) => lengthOf(offsetBetween(spotOf(you.jet), spotOf(seat.jet))));

  return clamp(1 - Math.min(...gaps, 1e6) / 210, 0, 1) ** 1.5;
}
