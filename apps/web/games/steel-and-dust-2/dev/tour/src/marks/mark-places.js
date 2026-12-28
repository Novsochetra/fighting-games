import { VIEW_HEIGHT, VIEW_WIDTH } from '../../../../src/config.js';

const RIDE = /^ride-(\d+)$/;

export const rideZoneId = (zoneIndex) => `ride-${zoneIndex}`;

export function rideOf(zoneId) {
  const [, index] = zoneId.match(RIDE) ?? [];

  return index === undefined ? null : Number(index);
}

// a zone's part of the road goes on to where the next one starts, as in a scan
export function zoneIdAt(mission, x) {
  const ahead = mission.zones.findIndex((zone) => zone.left > x);

  return String(Math.max(0, (ahead < 0 ? mission.zones.length : ahead) - 1));
}

const middleOf = ({ x, y, width, height }) => ({ x: x + width / 2, y: y + height / 2 });

function isWhollyIn(stop, mark) {
  return (
    mark.x >= stop.x &&
    mark.y >= stop.y &&
    mark.x + mark.width <= stop.x + VIEW_WIDTH &&
    mark.y + mark.height <= stop.y + VIEW_HEIGHT
  );
}

export function stopFor(mark, stops) {
  const middle = middleOf(mark);
  const away = ({ x, y }) =>
    Math.abs(x + VIEW_WIDTH / 2 - middle.x) + Math.abs(y + VIEW_HEIGHT / 2 - middle.y);

  const near = stops.filter(({ zone }) => zone === mark.zone);
  const whole = near.filter((stop) => isWhollyIn(stop, mark));
  const [best] = (whole.length ? whole : near).toSorted((one, other) => away(one) - away(other));

  return best ?? { zone: mark.zone, x: Math.round(middle.x - VIEW_WIDTH / 2), y: 0 };
}

export const openMarks = (marks) => marks.filter(({ state }) => state === 'open');

export function numberMarks(marks) {
  const counts = new Map();

  return openMarks(marks)
    .toSorted((one, other) => one.x - other.x || one.y - other.y)
    .map((mark) => {
      const number = (counts.get(mark.zone) ?? 0) + 1;
      counts.set(mark.zone, number);

      return { mark, number };
    });
}

export const inZone = (numbered, zoneId) => numbered.filter(({ mark }) => mark.zone === zoneId);

export function countByZone(numbered) {
  return new Map(numbered.map(({ mark, number }) => [mark.zone, number]));
}
