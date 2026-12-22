import { randomOffset } from '../lib/random.js';
import { bodyAxes, drawnSpot, pathOf, velocityOf } from '../sim/jet.js';
import { place } from '../lib/axes.js';
import { clamp } from '../lib/scalar.js';
import { add, lengthOf, scale, subtract } from '../lib/vectors.js';
import { AIRCRAFT_MODELS } from '../models/aircraft/index.js';
import { PUFF } from './puff-cloud.js';

const SMOKE_GAP = 6.5;
const SKIM_HEIGHT = 26;

const modelOf = (seat) => AIRCRAFT_MODELS[seat.aircraft.id] ?? AIRCRAFT_MODELS.hanuman;

export const tipsOf = (seat) => {
  const axes = bodyAxes(seat.jet);
  const spot = drawnSpot(seat.jet);

  return modelOf(seat).tips.map((tip) => add(spot, place(axes, tip)));
};

export function trailStrength({ load, burner, bankRate }) {
  const pull = clamp((Math.abs(load) - 1.6) / 3.2, 0, 1);

  return clamp(pull * 0.85 + burner * 0.3 + Math.abs(bankRate) * 0.06, 0, 1);
}

// Smoke is laid at even gaps along the path, however long the frame was.
export function missileSmoke(puffs, laid, missile) {
  if (missile.age < 0.2) {
    laid.set(missile.id, missile.spot);
    return;
  }

  const last = laid.get(missile.id) ?? missile.spot;
  const step = subtract(missile.spot, last);
  const length = lengthOf(step);
  const count = Math.min(60, Math.floor(length / SMOKE_GAP));
  for (let i = 0; i < count; i++) {
    puffs.add({
      kind: PUFF.smoke,
      spot: add(last, scale(step, (i * SMOKE_GAP) / length)),
      speed: [randomOffset(1.6), 0.6 + randomOffset(1), randomOffset(1.6)],
      from: 1.7 + Math.random() * 0.5,
      upto: 5.5 + Math.random() * 4,
      grow: 0.42,
      life: 3 + Math.random() * 1.6,
    });
  }

  if (count || !laid.has(missile.id)) {
    laid.set(missile.id, count ? add(last, scale(step, (count * SMOKE_GAP) / length)) : last);
  }
}

export function hurtSmoke(puffs, seat, seconds) {
  const share = seat.hull / seat.aircraft.fight.hull;
  if (share > 0.45 || Math.random() > seconds * 60 * (0.9 - share)) {
    return;
  }

  const spot = add(drawnSpot(seat.jet), scale(pathOf(seat.jet), -11));
  puffs.add({
    kind: share < 0.22 && Math.random() < 0.3 ? PUFF.fire : PUFF.soot,
    spot,
    speed: add(scale(velocityOf(seat.jet), 0.12), [randomOffset(4), randomOffset(4), 0]),
    drag: 1.4,
    from: 0.8,
    upto: 5 + Math.random() * 4,
    life: 1.2 + Math.random() * 0.8,
  });
}

function sprayFrom(puffs, { jet, spot, strength }) {
  const side = [Math.cos(jet.heading), 0, -Math.sin(jet.heading)];
  const forward = [Math.sin(jet.heading), 0, Math.cos(jet.heading)];
  const pace = scale(forward, jet.speed * 0.9);

  for (const lean of [-1, 1, -1, 1, -1, 1]) {
    if (Math.random() < strength * 0.85) {
      const start = add(add(spot, scale(forward, -3)), scale(side, lean * 2.4));
      const kick = scale(side, lean * (4 + Math.random() * 12));
      puffs.add({
        kind: PUFF.spray,
        spot: [start[0], 0.4, start[2]],
        speed: add(add(kick, pace), [0, 5 + Math.random() * 17 * strength, 0]),
        drag: 0.5,
        fall: 17,
        from: 0.3,
        upto: 0.9 + Math.random() * 1.1,
        life: 0.7 + Math.random() * 0.6,
      });
    }
  }
}

export function skimWater({ puffs, ground }, { jet }, leavesWake) {
  const height = jet.y - 1;
  const isLow = jet.overWater && height < SKIM_HEIGHT;
  const spot = [jet.x, 0, jet.z];
  const strength = clamp(1.25 - height / SKIM_HEIGHT, 0, 1);

  if (isLow) {
    sprayFrom(puffs, { jet, spot, strength });
  }

  if (!leavesWake) {
    return;
  }

  ground.headWake(isLow ? { spot, strength } : null);
  const last = ground.lastWake();
  if (isLow && (!last || lengthOf(subtract(last.spot, spot)) > 26)) {
    ground.addWake({ spot, strength });
  }
}
