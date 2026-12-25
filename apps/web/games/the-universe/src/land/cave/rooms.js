import { coverOver } from './site.js';

const ROOF = 7;
const ABOVE_SEA = 3;
const DEEPEST = 130;
const HALL_FLOOR = 0.5;
const APART = 1.15;

function settled(site, size, { floorLimit, sink }) {
  const least = coverOver(site, size);
  const high = Math.min(-(size.tall + ROOF), least - ROOF) - sink;
  const floor = size.tall * HALL_FLOOR;
  const room = { ...size, high, floor };

  if (high - floor >= floorLimit) {
    return room;
  }

  // a room that would sit in the sea comes up again as far as its roof allows
  const raised = { ...room, high: floorLimit + floor };

  return raised.high <= high + sink ? raised : null;
}

function hallOf(site, random, floorLimit) {
  let wide = random.range(27, 34);
  let tall = random.range(15, 19);

  for (let i = 0; i < 4; i++) {
    const hall = settled(site, { x: 0, y: 0, wide, tall }, { floorLimit, sink: 0 });
    if (hall) {
      return hall;
    }

    wide *= 0.82;
    tall *= 0.76;
  }

  return null;
}

const isFree = (rooms, { x, y, wide }) =>
  rooms.every((room) => Math.hypot(room.x - x, room.y - y) > (room.wide + wide) * APART);

function roomUnderRoad(site, road, { random, floorLimit }) {
  const spot = road.spotAt(random.range(72, 118));
  if (!spot) {
    return null;
  }

  const size = { ...spot, wide: random.range(13, 21), tall: random.range(8, 13) };

  return settled(site, size, { floorLimit, sink: random.range(0, 14) });
}

function deepRoom(site, { random, floorLimit }) {
  const turn = random.range(0, Math.PI * 2);
  const far = random.range(52, 88);
  const size = {
    x: Math.cos(turn) * far,
    y: Math.sin(turn) * far,
    wide: random.range(15, 24),
    tall: random.range(9, 14),
  };

  return settled(site, size, { floorLimit, sink: random.range(2, 12) });
}

export function digRooms(site, { roads, random, seaAboveTop }) {
  const floorLimit = Math.max(seaAboveTop + ABOVE_SEA, -DEEPEST);
  const hall = hallOf(site, random, floorLimit);
  if (!hall) {
    return [];
  }

  const rooms = [hall];
  const addIfFree = (room) => {
    if (room && isFree(rooms, room)) {
      rooms.push(room);
    }
  };

  roads.forEach((road) => addIfFree(roomUnderRoad(site, road, { random, floorLimit })));
  for (let i = 0; i < 3 && rooms.length < 6; i++) {
    addIfFree(deepRoom(site, { random, floorLimit }));
  }

  return rooms;
}
