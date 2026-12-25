import { minus, unit } from '../vectors.js';
import { NO_FLOOR, TUBE_FLOOR } from './cave-shape.js';
import { doorOf, tubeBetween, tubesAlong, windingPath } from './tunnels.js';

const HEADINGS = 20;
const FARTHEST = 100;
const STRIDE = 3;
const MOUTHS = 3;
const MOUTHS_APART = 48;
const STEEPEST_WAY = 0.55;
const MOUTH = { inner: 4.6, outer: 7.6 };
const TRAIL_ROOM = 7;

function mouthAt(site, room, { turn, far }) {
  const at = (metres) =>
    site.groundAt(room.x + Math.cos(turn) * metres, room.y + Math.sin(turn) * metres);
  const ground = at(far);
  const cliff = at(far - 13) - ground;
  const fall = ground - at(far + 9);
  const floor = room.high - room.floor;
  const slope = Math.abs(ground - floor) / (far - room.wide * 0.6);
  const isDoor = cliff > MOUTH.outer * 1.6 + 2 && fall > 0.5 && fall < 11 && slope < STEEPEST_WAY;

  return isDoor
    ? {
        room,
        turn,
        ground,
        x: room.x + Math.cos(turn) * far,
        y: room.y + Math.sin(turn) * far,
        score: Math.min(cliff, 40) - slope * 22 - far * 0.12 - Math.abs(fall - 4),
      }
    : null;
}

function mouthsAhead(site, room, turn) {
  const found = [];
  for (let far = room.wide + 9; far < FARTHEST; far += STRIDE) {
    found.push(mouthAt(site, room, { turn, far }));
  }

  return found;
}

function findMouths(site, rooms, seaAboveTop) {
  const headings = Array.from({ length: HEADINGS }, (_, i) => (i / HEADINGS) * Math.PI * 2);

  return rooms
    .flatMap((room) => headings.flatMap((turn) => mouthsAhead(site, room, turn)))
    .filter((mouth) => mouth && mouth.ground > seaAboveTop + 1)
    .sort((one, other) => other.score - one.score);
}

const isAlone = (kept, { x, y }) =>
  kept.every((mouth) => Math.hypot(mouth.x - x, mouth.y - y) > MOUTHS_APART);

function digMouth(site, mouth, random) {
  const { room, turn, ground, x, y } = mouth;
  const end = { x, y, wide: MOUTH.outer, high: ground + MOUTH.outer * TUBE_FLOOR };
  const path = windingPath(site, doorOf(room, end, MOUTH.inner), end, { random, openEnd: 1 });
  const out = {
    x: x + Math.cos(turn) * 10,
    y: y + Math.sin(turn) * 10,
    wide: MOUTH.outer * 1.1,
    high: end.high - 1,
  };
  const at = site.place(end.x, end.y, end.high);

  return {
    tubes: tubesAlong(site, [...path, out]),
    opening: {
      kind: 'mouth',
      at,
      out: unit(minus(site.place(out.x, out.y, end.high), at)),
      wide: MOUTH.outer * 0.95,
    },
  };
}

export function digMouths(site, { rooms, random, seaAboveTop }) {
  const kept = [];
  for (const mouth of findMouths(site, rooms, seaAboveTop)) {
    if (kept.length < MOUTHS && isAlone(kept, mouth)) {
      kept.push(mouth);
    }
  }

  return kept.map((mouth) => digMouth(site, mouth, random));
}

function shaftSpot(site, room, { random, pathAt, share }) {
  for (let i = 0; i < 14; i++) {
    const turn = random.range(0, Math.PI * 2);
    const far = room.wide * random.range(share[0], share[1]);
    const spot = { x: room.x + Math.cos(turn) * far, y: room.y + Math.sin(turn) * far };
    const ground = site.groundAt(spot.x, spot.y);
    const isLevel = [0, 1, 2, 3].every((side) => {
      const angle = (side * Math.PI) / 2;

      return (
        Math.abs(
          site.groundAt(spot.x + Math.cos(angle) * 6, spot.y + Math.sin(angle) * 6) - ground,
        ) < 5
      );
    });
    if (isLevel && pathAt(site.aim(spot.x, spot.y)) > TRAIL_ROOM) {
      return { ...spot, ground, far };
    }
  }

  return null;
}

export function digShaft(site, room, { random, pathAt, wide, share = [0.15, 0.5] }) {
  const spot = shaftSpot(site, room, { random, pathAt, share });
  if (!spot) {
    return null;
  }

  const ceiling = room.tall * Math.sqrt(1 - (spot.far / room.wide) ** 2);
  const low = { ...spot, high: room.high + ceiling * 0.55, wide: wide * 1.35 };
  const high = { ...spot, high: spot.ground + 7, wide };
  const up = site.aim(spot.x, spot.y);

  return {
    spot,
    tubes: [tubeBetween(site, low, high, NO_FLOOR)],
    opening: {
      kind: 'sky',
      at: site.place(spot.x, spot.y, spot.ground),
      out: up,
      wide: wide * 1.05,
    },
  };
}
