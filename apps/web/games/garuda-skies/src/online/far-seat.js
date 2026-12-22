import { SHIELD_SECONDS } from '../data/rules.js';
import { createTrack } from './track.js';
import { unpackJet } from './packed-jet.js';

const FALLEN_MS = 1200;

function place(seat, state, seconds) {
  const { jet } = seat;
  const pitchRate = (state.pitch - jet.pitch) / Math.max(seconds, 0.001);
  const { hull, alive, shield, firing, ...flight } = state;
  Object.assign(jet, flight, { pitchRate: jet.pitchRate * 0.8 + pitchRate * 0.2 });
  jet.load = 1 + Math.abs(jet.turnRate) * 4;
  jet.throttle = 0.7 + jet.burner * 0.3;

  const share = seat.aircraft.fight.hull * hull;
  seat.unhurt = share < seat.hull - 0.5 ? 0 : seat.unhurt + seconds;
  seat.hull = share;
  seat.shield = shield ? SHIELD_SECONDS : 0;
  seat.gun.firing = firing && alive;
}

// A far seat goes down when the server says so and is back when its own page says it flies again.
export function createFarControl({ now, onBack }) {
  const track = createTrack(now);
  let fellAt = -Infinity;

  return {
    hear: (numbers, at) => {
      const state = unpackJet(numbers);
      if (state) {
        track.hear(state, at);
      }
    },

    fell: () => {
      fellAt = now();
    },

    follow: (seat, seconds) => {
      const state = track.now();
      if (!state) {
        return;
      }

      const mayReturn = state.alive && now() - fellAt > FALLEN_MS;
      if (!seat.alive && mayReturn) {
        seat.alive = true;
        onBack(seat);
      }

      if (seat.alive && state.alive) {
        place(seat, state, seconds);
      }
    },
  };
}
