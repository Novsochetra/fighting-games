import { along, size } from '../vectors.js';
import { BLEND, ROUGH } from './cave-shape.js';

const SPARE = ROUGH.reduce((sum, { reach }) => sum + reach, BLEND);

const ball = ([x, y, deep], reach) => ({ x, y, deep, squared: (reach + SPARE) ** 2 });

// The open air of a cave never leaves these balls. Most places are in none of them, and telling so
// costs far less than the shape of the cave itself, which the plants ask about hundreds of times in
// a frame.
export const ballsAround = ({ rooms, tubes }) => [
  ...rooms.map((room) => ball(room.at, Math.max(room.wide, room.tall))),
  ...tubes.map(({ from, way, wide, wideEnd }) =>
    ball(along(from, way, 0.5), size(way) / 2 + Math.max(wide, wideEnd)),
  ),
];

export const isInBall = (balls, [x, y, deep]) =>
  balls.some((one) => (one.x - x) ** 2 + (one.y - y) ** 2 + (one.deep - deep) ** 2 < one.squared);
