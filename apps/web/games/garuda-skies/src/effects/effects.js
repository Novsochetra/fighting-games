import { spotOf, velocityOf } from '../sim/jet.js';
import { add, scale } from '../lib/vectors.js';
import { randomOffset } from '../lib/random.js';
import { breakApart, burstInAir, shockRing, sparks, strikeLand, strikeWater } from './blasts.js';
import { createGroundMarks } from './ground-marks.js';
import { hurtSmoke, missileSmoke, skimWater, tipsOf, trailStrength } from './jet-traces.js';
import { createPuffCloud } from './puff-cloud.js';
import { createTrails } from './trails.js';

const around = () => [randomOffset(1), randomOffset(1), randomOffset(1)];

function strike(effects, { missile, inAir, water, terrain }) {
  if (inAir) {
    burstInAir(effects, missile.spot, { size: 0.85 });
    return;
  }

  const [x, , deep] = missile.spot;
  const spot = [x, water ? 0 : terrain.height(x, deep), deep];
  (water ? strikeWater : strikeLand)(effects, spot);
}

function shotLands(effects, { round }) {
  if (round.isHit) {
    const { jet } = round.target;
    const spot = add(spotOf(jet), around());
    const drift = velocityOf(jet);
    sparks(effects.puffs, spot, { count: 2, size: 0.25, aim: around, drift });
  }
}

const REACTIONS = {
  strike: (effects, event, terrain) => strike(effects, { ...event, terrain }),
  round: shotLands,

  down: (effects, { seat, spot }) => {
    breakApart(effects, spot, velocityOf(seat.jet));
    effects.trails.drop(seat.id);
  },

  back: (effects, { seat }) => effects.trails.drop(seat.id),

  burner: (effects, { seat }) => {
    const { jet } = seat;
    const spot = add(spotOf(jet), scale(velocityOf(jet), -0.03));
    shockRing(effects.puffs, spot, { from: 3, upto: 26, life: 0.45 });
  },
};

export function createEffects(terrain) {
  const effects = {
    puffs: createPuffCloud(),
    ground: createGroundMarks(),
    trails: createTrails(),
  };
  const laid = new Map();

  const traceSeat = (seat, isYou, seconds) => {
    if (!seat.alive) {
      return;
    }

    const strength = trailStrength(seat.jet);
    effects.trails.extend(seat.id, tipsOf(seat), { strength, isNear: isYou });
    skimWater(effects, seat, isYou);
    hurtSmoke(effects.puffs, seat, seconds);
  };

  return {
    react: (event) => REACTIONS[event.type]?.(effects, event, terrain),

    update: (match, you, seconds) => {
      match.seats.forEach((seat) => traceSeat(seat, seat === you, seconds));
      match.missiles.forEach((missile) => missileSmoke(effects.puffs, laid, missile));
      for (const id of laid.keys()) {
        if (!match.missiles.some((missile) => missile.id === id)) {
          laid.delete(id);
        }
      }

      effects.puffs.update(seconds);
      effects.ground.update(seconds);
    },

    write: (eye, tracers) => ({
      puffs: effects.puffs.numbersFor(eye),
      ribbons: effects.trails.write(eye, tracers),
      ...effects.ground.write(eye),
    }),
  };
}
