import { axesAlong } from '../lib/axes.js';
import { DEGREE, TAU } from '../lib/scalar.js';
import { add, lengthOf, normalize, scale, subtract } from '../lib/vectors.js';
import { offsetBetween } from '../lib/wrapped.js';
import { worldOf } from '../data/worlds.js';
import { drawnSpot, spotOf } from '../sim/jet.js';
import { createMatch } from '../sim/match.js';
import { startPlaces } from '../sim/places.js';
import { createSeat } from '../sim/seat.js';
import { lazyCommand } from '../sim/commands.js';
import { Session } from './session.js';

const CUT_SECONDS = 9;

// The jet stands off the middle, out from under the card: beside it, or over it where the phone is
// held upright, and seen through a wider lens there, or its wings would not fit.
const HANGAR_VIEWS = {
  wide: { aside: 0.2, view: 46 * DEGREE, shift: 0 },
  upright: { aside: 0, view: 74 * DEGREE, shift: -0.34 },
};

const lookFrom = (eye, target, rest) => ({
  eye,
  axes: axesAlong(normalize(subtract(target, eye))),
  shift: 0,
  ...rest,
});

const unshielded = (seat) => Object.assign(seat, { shield: 0 });

export function createAttract({ world, terrain }) {
  const places = startPlaces({ world: world.id, count: 4, terrain });
  const seats = places.map((start, i) =>
    unshielded(createSeat({ id: 11 + i, name: '', look: (i * 2 + 3) % 5, control: 'bot', start })),
  );
  const match = createMatch({ terrain, seats, rules: { level: 1, endless: true } });
  const session = new Session({ world, match, you: seats[0] });

  return {
    session,
    command: () => null,

    pose: ({ isUpright = false } = {}) => {
      const { time } = match;
      const star = seats[Math.floor(time / CUT_SECONDS) % seats.length];
      session.you = star;
      const spot = drawnSpot(star.jet);
      const rival = spotOf(seats[(seats.indexOf(star) + 1) % seats.length].jet);
      const away = normalize(offsetBetween(spot, rival));
      const swing = Math.sin(time * 0.4) * 16;
      const side = [away[2] * swing, 9 + Math.sin(time * 0.23) * 3, -away[0] * swing];
      const eye = add(add(spot, scale(away, -34)), side);
      eye[1] = Math.max(eye[1], terrain.height(eye[0], eye[2]) + 5);

      return lookFrom(eye, add(spot, scale(away, 40)), { view: (isUpright ? 76 : 58) * DEGREE });
    },
  };
}

export function createHangar({ world, terrain, look }) {
  const { start } = worldOf(world.id);
  const place = { ...start, heading: start.heading * DEGREE };
  const seat = unshielded(createSeat({ id: 1, name: '', look, control: 'you', start: place }));
  const match = createMatch({ terrain, seats: [seat], rules: { endless: true } });
  const session = new Session({ world, match, you: seat });
  const height = Math.max(place.y, terrain.height(place.x, place.z) + 260);
  const turn = { angle: 2.5, push: 0.32 };

  return {
    session,
    command: () => ({ ...lazyCommand(seat.jet, { time: match.time, ...place, height }) }),

    spin: (push) => {
      turn.push = push;
    },

    update: (seconds) => {
      turn.angle = (turn.angle + turn.push * seconds) % TAU;
      turn.push += (0.32 - turn.push) * Math.min(1, seconds * 1.4);
    },

    pose: ({ isUpright = false } = {}) => {
      const { aside, ...lens } = HANGAR_VIEWS[isUpright ? 'upright' : 'wide'];
      const spot = drawnSpot(seat.jet);
      const angle = seat.jet.heading + turn.angle;
      const lift = 0.3 + Math.sin(match.time * 0.4) * 0.1;
      const from = [
        Math.sin(angle) * Math.cos(lift),
        Math.sin(lift),
        Math.cos(angle) * Math.cos(lift),
      ];
      const eye = add(spot, scale(from, 26));
      const right = [-from[2], 0, from[0]];
      const target = add(spot, scale(right, aside * 26 * lengthOf(right)));

      return lookFrom(eye, target, lens);
    },
  };
}
