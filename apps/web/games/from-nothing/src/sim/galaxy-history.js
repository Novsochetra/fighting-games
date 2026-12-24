import { Rng, clamp, lerp, smooth } from './core.js';
import { placeName } from './names.js';

export const SHAPE = { spiral: 0, barred: 1, round: 2, ring: 3, ragged: 4 };

export const APPROACH = 1300;
const AFTERGLOW = 700;
const HEAD_ON = 0.2;
const HOME_SETTLES = 320;
const FULL_SIZE_STARS = 180;
const MOST_MEALS = 4;

// A round or a ring galaxy is what a crash leaves, so before its crash it was a disk.
const madeByCrash = ({ type }) => type === SHAPE.round || type === SHAPE.ring;

function crashOf(galaxy, rng) {
  if (galaxy.home) {
    return { time: rng.range(7600, 10800), leaves: SHAPE.round };
  }

  if (madeByCrash(galaxy)) {
    return { time: galaxy.born + rng.range(700, 2600), leaves: galaxy.type };
  }

  const leaves = rng.next() < HEAD_ON ? SHAPE.ring : SHAPE.round;
  const time = galaxy.born + 3200 + 16000 * rng.next();

  return rng.next() < 0.55 ? { time, leaves } : null;
}

const mealsOf = (galaxy, rng) =>
  Array.from({ length: rng.int(MOST_MEALS + 1) }, () =>
    Math.round(galaxy.born + 500 + 9000 * rng.next() ** 1.6),
  ).sort((one, other) => one - other);

// All of a galaxy's life follows from its seed, so any moment is read without playing the ones
// before it, and going back in time costs nothing.
export function historyOf(galaxy) {
  const rng = new Rng(galaxy.seed, 7001);
  const crash = crashOf(galaxy, rng);
  const guest = placeName(galaxy.seed, 7002);

  return {
    born: galaxy.born,
    settles: galaxy.home ? HOME_SETTLES : rng.range(500, 1300),
    crash: crash && { ...crash, time: Math.round(crash.time), guest, size: rng.range(0.5, 0.95) },
    meals: mealsOf(galaxy, rng),
    fades: rng.range(3500, 8500),
    side: rng.range(0, Math.PI * 2),
    shapeBeforeCrash: galaxy.type === SHAPE.barred ? SHAPE.barred : SHAPE.spiral,
  };
}

const pulse = (since, length) => (since < 0 ? 0 : Math.exp(-since / length));

function shapeNow({ type }, { crash, shapeBeforeCrash }, now) {
  if (crash && now >= crash.time) {
    return crash.leaves;
  }

  return type === SHAPE.ragged ? SHAPE.ragged : shapeBeforeCrash;
}

function guestNow({ crash, side }, now) {
  const left = crash ? crash.time - now : -1;
  if (left <= 0 || left > APPROACH) {
    return null;
  }

  const near = 1 - left / APPROACH;

  return {
    name: crash.guest,
    size: crash.size,
    away: 2.6 * (1 - near) ** 0.8 * (0.72 + 0.28 * Math.cos(near * Math.PI * 5)),
    angle: side + near * near * 7,
  };
}

function sunsBornPerYear(galaxy, history, now) {
  const age = now - history.born;
  const gas = Math.exp(-Math.max(0, age - 1200) / history.fades);
  const sinceCrash = history.crash ? now - history.crash.time : -1;
  const burst = pulse(sinceCrash, AFTERGLOW / 2) * 9 + (guestNow(history, now) ? 1.6 : 0);
  const gasAfterCrash = sinceCrash > 0 ? smooth(AFTERGLOW * 3, 0, sinceCrash) : 1;
  const fullBirthRate = (galaxy.R / 300) ** 2 * 9;

  return fullBirthRate * smooth(0, 700, age) * gas * lerp(0.04, 1, gasAfterCrash) * (1 + burst);
}

function starsHeld(galaxy, history, now) {
  const age = Math.max(0, now - history.born);
  const ownStars = FULL_SIZE_STARS * (galaxy.R / 300) ** 2.4 * (1 - Math.exp(-age / history.fades));
  const eaten = history.meals.filter((time) => time <= now).length * 0.04;
  const joined = history.crash && now >= history.crash.time ? history.crash.size ** 2 * 0.7 : 0;

  return ownStars * (1 + eaten + joined);
}

function quasarNow(galaxy, { born, crash }, now) {
  const young = galaxy.active ? smooth(250, 700, now - born) * smooth(4200, 2800, now - born) : 0;
  const lit = crash ? pulse(now - crash.time - 60, AFTERGLOW) : 0;

  return Math.max(young, lit > 0.05 ? lit : 0);
}

export function galaxyAt(galaxy, now, history = historyOf(galaxy)) {
  const order = smooth(0.15, 1, (now - history.born) / history.settles);
  const newStars = sunsBornPerYear(galaxy, history, now);

  return {
    exists: now >= history.born,
    type: shapeNow(galaxy, history, now),
    order,
    size: lerp(0.45, 1, order),
    light: smooth(0, 120, now - history.born),
    newStars,
    blue: clamp(newStars / (4 * (galaxy.R / 300) ** 2)),
    stars: starsHeld(galaxy, history, now),
    quasar: quasarNow(galaxy, history, now),
    guest: guestNow(history, now),
    crashed: Boolean(history.crash) && now >= history.crash.time,
  };
}
