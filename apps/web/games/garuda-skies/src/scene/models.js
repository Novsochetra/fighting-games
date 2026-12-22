import { AIRCRAFT_SKINS } from '../art/aircraft.js';
import { SHADOW_LIMIT } from '../engine/limits.js';
import { axesAlong, place } from '../lib/axes.js';
import { clamp, smooth } from '../lib/scalar.js';
import { add, lengthOf, scale } from '../lib/vectors.js';
import { offsetBetween } from '../lib/wrapped.js';
import { AIRCRAFT_MODELS } from '../models/aircraft/index.js';
import { bodyAxes, drawnSpot } from '../sim/jet.js';

const RAILS_SEEN_FROM = 260;
const BLINKS = 7;

const skinOf = (seat) => AIRCRAFT_SKINS[seat.aircraft.id] ?? AIRCRAFT_SKINS.hanuman;
const modelOf = (seat) => AIRCRAFT_MODELS[seat.aircraft.id] ?? AIRCRAFT_MODELS.hanuman;

// Far jets are drawn a little larger than they are, or a rival a mile off would be one dot.
const grownBy = (distance) => clamp(distance / 620, 1, 2.6);

const flickerAt = (time) => 1 + Math.sin(time * 61) * 0.06 + Math.sin(time * 97) * 0.05;

const solidityOf = ({ distance, isYou, inside }) =>
  isYou ? smooth(8, 17, distance) * (1 - inside ** 6) * 1.01 : 1.01;

const whitenessOf = ({ unhurt, shield }, time) =>
  Math.max(
    clamp(1 - unhurt * 9, 0, 1) * 0.8,
    shield > 0 ? 0.28 + Math.sin(time * BLINKS * Math.PI) * 0.28 : 0,
  );

function drawRails(list, seat, { body, offset, solidity }) {
  const { rails, isStealthy } = modelOf(seat);
  rails.forEach((rail, i) => {
    if (seat.rails[i] <= 0 && !isStealthy) {
      const spot = add(offset, place(body, rail));
      list.models.push({ shape: 'missile', skin: skinOf(seat), body, offset: spot, solidity });
    }
  });
}

function drawBurners(list, seat, { body, offset, solidity, grown, time }) {
  const { burner } = seat.jet;
  if (burner <= 0.03) {
    return;
  }

  for (const plume of modelOf(seat).plumes) {
    const spot = place(body, scale([plume.x, plume.y, plume.place], grown));
    list.plumes.push({
      skin: skinOf(seat),
      body,
      offset: add(offset, spot),
      width: plume.radius * (1 + burner * 0.15) * grown,
      length: burner * 9.5 * flickerAt(time) * grown,
      solidity,
    });
  }
}

function drawSeat(list, seat, { eye, you, inside, time }) {
  const offset = offsetBetween(eye, drawnSpot(seat.jet));
  const distance = lengthOf(offset);
  const isYou = seat === you;
  const solidity = solidityOf({ distance, isYou, inside });
  if (solidity <= 0.02) {
    return;
  }

  const body = bodyAxes(seat.jet);
  const grown = isYou ? 1 : grownBy(distance);
  list.models.push({
    shape: seat.aircraft.id,
    skin: skinOf(seat),
    body,
    offset,
    stretch: [grown, grown, grown],
    solidity,
    heat: 0.12 + seat.jet.burner * 0.88,
    hit: whitenessOf(seat, time),
  });

  drawBurners(list, seat, { body, offset, solidity, grown, time });
  if (distance < RAILS_SEEN_FROM) {
    drawRails(list, seat, { body, offset, solidity });
  }
}

function drawMissile(list, missile, { eye, time, looks }) {
  const body = axesAlong(missile.dir);
  const offset = offsetBetween(eye, missile.spot);
  const grown = grownBy(lengthOf(offset)) * 1.5;
  const skin = looks[missile.look] ?? AIRCRAFT_SKINS.hanuman;
  list.models.push({ shape: 'missile', skin, body, offset, stretch: [grown, grown, grown] });

  if (missile.age > 0.2) {
    const tail = add(offset, scale(missile.dir, -1.6 * grown));
    const length = 5.4 * grown * flickerAt(time + missile.sway);
    list.plumes.push({ skin, body, offset: tail, width: 0.5 * grown, length });
  }
}

export function listModels({ match, ...sight }) {
  const list = { models: [], plumes: [] };
  match.seats.filter(({ alive }) => alive).forEach((seat) => drawSeat(list, seat, sight));
  match.missiles.forEach((missile) => drawMissile(list, missile, sight));

  return list;
}

export function writeShadows(shadows, seats, eye) {
  const near = seats
    .filter(({ alive }) => alive)
    .map((seat) => ({ seat, offset: offsetBetween(eye, drawnSpot(seat.jet)) }))
    .sort((first, second) => lengthOf(first.offset) - lengthOf(second.offset))
    .slice(0, SHADOW_LIMIT);

  near.forEach(({ seat, offset }, i) => {
    const [right, , forward] = bodyAxes(seat.jet);
    shadows.spots.set([...offset, 0], i * 4);
    shadows.axes.set([right[0], right[2], forward[0], forward[2]], i * 4);
  });
  shadows.count = near.length;
}
