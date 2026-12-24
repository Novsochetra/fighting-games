import { Universe } from '../../src/sim/universe.js';
import { withPortableMath } from '../../../../packages/recording/src/portable-math.js';

const whole = (value) => Math.round(value);

const aliveIn = ({ species }) => [...species.values()].filter(({ died }) => died === null);

const planetAt = (time, { name, T: warmth, stage, life }) => ({
  time,
  name,
  warmth: whole(warmth),
  stage,
  kinds: life.species.size,
  alive: aliveIn(life).length,
});

const eventOf = ({ t: time, planet, kind, text }) => ({ time, planet, kind, text });

export function recordHistory(setup, moments) {
  return withPortableMath(() => {
    const universe = new Universe(setup);
    const seen = moments.flatMap((time) => {
      universe.goto(time);

      return universe.planets.map((planet) => planetAt(time, planet));
    });

    return { moments: seen, events: universe.events.map(eventOf) };
  });
}
