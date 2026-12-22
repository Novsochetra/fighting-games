import { createBrain } from '../sim/bots.js';
import { seatOf } from '../sim/combat.js';
import { endMatch } from '../sim/match.js';
import { startPlaces } from '../sim/places.js';
import { createSeat } from '../sim/seat.js';
import { createFarControl } from './far-seat.js';
import { createLink, createTeller } from './net-link.js';
import { drawFarRounds, hearDown, hearEvent, hearSkies } from './net-news.js';
import { seatPlan } from './seat-plan.js';

const PLACES = 18;

function writeTally(match, tally) {
  for (const seat of match.seats) {
    [seat.points, seat.downs] = tally[seat.id] ?? [0, 0];
  }
}

function createSeating({ room, places, onBack }) {
  const controlFor = (control) => ({
    control,
    brain: control === 'bot' ? createBrain(room.now.settings.level, Math.random) : null,
    track: control === 'far' ? createFarControl({ now: room.clock.now, onBack }) : null,
  });

  const makeSeat = (plan) =>
    Object.assign(
      createSeat({ ...plan, start: places[plan.id % PLACES] }),
      controlFor(plan.control),
    );

  const keepSeat = (seat, { control }) =>
    seat.control === control ? seat : Object.assign(seat, controlFor(control));

  return {
    make: () => seatPlan(room.now, room.you).map(makeSeat),

    renew: (match) =>
      seatPlan(room.now, room.you).map((plan) => {
        const seat = seatOf(match, plan.id);

        return seat?.look === plan.look ? keepSeat(seat, plan) : makeSeat(plan);
      }),
  };
}

const setClock = (match, { clock, now: { startsAt, endsAt } }) => {
  const now = clock.now();
  match.countdown = Math.max(0, (startsAt - now) / 1000);
  match.left = Math.max(0, (endsAt - Math.max(startsAt, now)) / 1000);
};

export class NetMatch {
  constructor({ room, world, terrain }) {
    this.room = room;
    this.link = createLink(room);
    this.tell = createTeller(room);
    this.seating = createSeating({
      room,
      places: startPlaces({ world, count: PLACES, terrain }),
      onBack: (seat) => this.match.emit('back', { seat }),
    });
  }

  makeSeats() {
    return this.seating.make();
  }

  join(match) {
    this.match = match;
    writeTally(match, this.room.now.tally);
    setClock(match, this.room);
  }

  // A match that is over keeps its seats, or a winner who leaves would be gone from the results.
  renew() {
    if (this.match.phase === 'over') {
      return;
    }

    this.match.seats = this.seating.renew(this.match);
    writeTally(this.match, this.room.now.tally);
  }

  hear(message) {
    const { match } = this;
    if (message.type === 'skies') {
      hearSkies(match, message);
    } else if (message.type === 'event') {
      hearEvent(match, message);
    } else if (message.type === 'down') {
      hearDown(match, message);
      writeTally(match, message.tally);
    } else if (message.type === 'over') {
      writeTally(match, message.tally);
      endMatch(match, message.winner);
    }
  }

  update(seconds) {
    setClock(this.match, this.room);
    drawFarRounds(this.match, seconds);
    this.tell(this.match, seconds);
  }
}
