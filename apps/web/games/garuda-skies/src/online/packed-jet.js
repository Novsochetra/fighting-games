import { clamp } from '../lib/scalar.js';

const round = (value, scale) => Math.round(value * scale) / scale;

const FLAGS = { alive: 1, shield: 2, firing: 4 };

export function packJet(seat) {
  const { jet } = seat;
  const flags =
    (seat.alive ? FLAGS.alive : 0) +
    (seat.shield > 0 ? FLAGS.shield : 0) +
    (seat.gun.firing ? FLAGS.firing : 0);

  return [
    round(jet.x, 10),
    round(jet.y, 10),
    round(jet.z, 10),
    round(jet.heading, 1000),
    round(jet.pitch, 1000),
    round(jet.bank, 1000),
    round(jet.speed, 10),
    round(jet.turnRate, 1000),
    round(jet.burner, 100),
    round(jet.rollLeft * jet.rollSide, 100),
    round(seat.hull / seat.aircraft.fight.hull, 100),
    flags,
  ];
}

const LENGTH = 12;

// Numbers from another page are checked before they move anything here.
export function unpackJet(numbers) {
  if (!Array.isArray(numbers) || numbers.length < LENGTH || !numbers.every(Number.isFinite)) {
    return null;
  }

  const [x, y, deep, heading, pitch, bank, speed, turnRate, burner, roll, hull, flags] = numbers;

  return {
    x,
    y: clamp(y, 0, 4000),
    z: deep,
    heading,
    pitch: clamp(pitch, -1.5, 1.5),
    bank: clamp(bank, -1.6, 1.6),
    speed: clamp(speed, 0, 700),
    turnRate: clamp(turnRate, -2, 2),
    burner: clamp(burner, 0, 1),
    rollLeft: clamp(Math.abs(roll), 0, 1),
    rollSide: roll < 0 ? -1 : 1,
    hull: clamp(hull, 0, 1),
    alive: (flags & FLAGS.alive) !== 0,
    shield: (flags & FLAGS.shield) !== 0,
    firing: (flags & FLAGS.firing) !== 0,
  };
}
