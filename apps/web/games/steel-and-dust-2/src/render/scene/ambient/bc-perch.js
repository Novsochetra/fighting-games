import { cycled, drawStanding } from './bc-draw.js';
import { takeFright } from './bc-startle.js';
import { swimAt } from './swim-path.js';

// it gathers pace over these ticks, and fades over the last of its flight
const GATHER = 18;
const FADE = 24;

// `gravity` brings a hopper down again
export function flightOf({ vx = 1.6, vy = 1, gravity = 0, ceiling = 30 }, since, foot) {
  const eased = since < GATHER ? (since * since) / (2 * GATHER) : since - GATHER / 2;
  const up = vy * eased - (gravity * since * since) / 2;

  return { across: vx * eased, foot: Math.max(Math.min(ceiling, foot), foot - up) };
}

// where it goes about on its own before anyone comes: to and fro with a rest at each end (`stalks`),
// walking while it moves and standing while it rests
export function walkAt(perch, tick) {
  if (!perch.stalks) {
    return { x: perch.x, name: cycled(perch.frames, tick + (perch.phase ?? 0), perch.period) };
  }

  const at = swimAt({ ...perch.stalks, paces: true }, tick + (perch.phase ?? 0));
  const frames = at.moves ? perch.stalks.frames : perch.frames;
  const period = at.moves ? perch.stalks.period : perch.period;

  return { x: at.x, name: cycled(frames, tick, period), flip: at.direction < 0 };
}

function awayFrom(perch, flight) {
  const { flees } = perch;
  const gone = flees.ticks ?? 150;
  if (flight.since >= gone) {
    return null;
  }

  const { across, foot } = flightOf(flees, flight.since, perch.foot);
  if (flees.gravity && flight.since > GATHER && foot >= perch.foot + (flees.drop ?? 0)) {
    return null;
  }

  return {
    across: across * flight.away,
    foot,
    name: cycled(flees.frames, flight.since, flees.period),
    flip: flight.away < 0,
    alpha: Math.min(1, (gone - flight.since) / FADE),
  };
}

function placeOf(perch, air) {
  const { tick, game, zoneLeft = 0, effect } = air;
  const walk = walkAt(perch, tick);
  const rest = { ...walk, flip: walk.flip ?? perch.faces === 'left', foot: perch.foot };
  if (!perch.flees || (effect.parallax ?? 1) !== 1) {
    return rest;
  }

  const spot = { x: zoneLeft + walk.x, row: perch.foot };
  const flight = takeFright(perch, spot, { game, tick });
  if (!flight) {
    return rest;
  }

  const away = awayFrom(perch, flight);

  return away && { ...away, x: walk.x + away.across };
}

export function drawPerches(painter, air) {
  const shift = air.cameraX * (air.effect.parallax ?? 1);

  for (const perch of air.effect.perches) {
    const at = placeOf(perch, air);
    if (at) {
      const sunk = at.foot === perch.foot ? (perch.sink ?? 0) : 0;
      const image = air.sprites?.[at.name]?.image;
      const shown = image ? 1 - sunk / image.height : 1;
      drawStanding(painter, air.sprites, at.name, {
        ...at,
        x: at.x - shift,
        foot: at.foot + sunk,
        shown,
      });
    }
  }
}
