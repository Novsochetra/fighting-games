import { BOT_LEVELS, GUN } from '../data/rules.js';
import { createBrain, thinkBot } from './bots.js';
import { burnBoost } from './boost.js';
import { dropShield, hurt, mend, waitToReturn } from './combat.js';
import { fly, startRoll } from './fly.js';
import { runGun } from './gun.js';
import { flyMissiles, launch, shakeOff } from './launching.js';
import { keepLock } from './lock.js';
import { isOwned } from './seat.js';
import { leaderOf, winnerOf } from './standings.js';
import { createTracer, flyTracers } from './tracers.js';

const LONGEST_STEP = 1 / 40;

function fireGun(match, seat, seconds) {
  const skill = seat.brain ? seat.brain.gun : 0.9;
  const round = runGun(seat, match.seats, { seconds, skill, random: match.random });
  if (!round) {
    return;
  }

  dropShield(seat);
  match.tracers.push(createTracer(seat, { dir: round.dir, reach: round.distance }));
  match.emit('round', { seat, round });

  if (round.isHit) {
    const shot = { by: seat.id, damage: GUN.damage, weapon: 'gun' };
    if (isOwned(round.target)) {
      hurt(match, round.target, shot);
    } else {
      match.link?.gunHit(round.target.id, shot);
    }
  }
}

function flyOwned(match, seat, command, seconds) {
  const burner = burnBoost(seat, command.burner, seconds);
  const wasLit = seat.jet.burner > 0.3;
  fly(seat.jet, { ...command, burner }, match.terrain, seconds);
  if (!wasLit && seat.jet.burner > 0.3) {
    match.emit('burner', { seat });
  }

  mend(seat, seconds);
  if (match.phase === 'flying' && match.seats.length > 1) {
    if (keepLock(seat, match.seats, seconds)) {
      match.emit('locked', { seat });
    }

    fireGun(match, seat, seconds);
  }
}

function stepSeat(match, seat, command, seconds) {
  if (!isOwned(seat)) {
    seat.track?.follow(seat, seconds);
    return;
  }

  if (!seat.alive) {
    waitToReturn(match, seat, seconds);
    return;
  }

  const wanted = seat.control === 'bot' ? thinkBot(match, seat, seconds) : command;
  flyOwned(match, seat, wanted, seconds);
}

function keepClock(match, seconds) {
  match.time += seconds;
  if (match.phase === 'ready') {
    match.countdown -= seconds;
    if (match.countdown <= 0) {
      match.phase = 'flying';
      match.emit('start', {});
    }

    return;
  }

  if (match.phase !== 'flying' || match.rules.endless) {
    return;
  }

  match.left = Math.max(0, match.left - seconds);
  const leader = leaderOf(match.seats);
  if (!match.link && (match.left === 0 || leader.points >= match.rules.goal)) {
    endMatch(match, winnerOf(match.seats));
  }
}

export function endMatch(match, winner) {
  if (match.phase !== 'over') {
    match.phase = 'over';
    match.winner = winner;
    match.emit('over', { winner });
  }
}

function stepOnce(match, command, seconds) {
  keepClock(match, seconds);
  match.seats.forEach((seat) => stepSeat(match, seat, command, seconds));
  flyMissiles(match, seconds);
  match.tracers = flyTracers(match.tracers, seconds);
}

export function createMatch({ terrain, seats, rules, random = Math.random, link = null }) {
  const events = [];
  const match = {
    terrain,
    seats,
    rules,
    random,
    link,
    missiles: [],
    tracers: [],
    launches: 0,
    time: 0,
    left: rules.seconds ?? 0,
    countdown: rules.countdown ?? 0,
    phase: rules.countdown ? 'ready' : 'flying',
    winner: null,
    emit: (type, details) => events.push({ type, ...details }),
    drain: () => events.splice(0),
  };

  for (const seat of seats) {
    if (seat.control === 'bot') {
      seat.brain = createBrain(Math.min(rules.level ?? 1, BOT_LEVELS.length - 1), random);
    }
  }

  return Object.assign(match, {
    // A slow frame is flown in short steps, or a fast jet would pass through a hill.
    step: (seconds, command) => {
      const count = Math.max(1, Math.ceil(seconds / LONGEST_STEP));
      for (let i = 0; i < count; i++) {
        stepOnce(match, command, seconds / count);
      }
    },

    roll: (seat, side) => {
      if (seat.alive && startRoll(seat.jet, side)) {
        shakeOff(match, seat);
        match.emit('roll', { seat });
      }
    },

    fire: (seat) => launch(match, seat),
  });
}
