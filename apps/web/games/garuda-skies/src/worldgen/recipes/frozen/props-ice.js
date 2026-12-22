import { TILE } from '../../../config.js';
import { TAU } from '../../../lib/scalar.js';
import { highestBank, scatterProps } from '../seek.js';
import { glacier, lake } from './courses.js';
import { SHOWPIECES } from './places.js';

const glacierGap = ({ x, z }) => glacier('gap', x / TILE, z / TILE);
const isLake = ({ x, z }) => lake('gap', x / TILE, z / TILE) < 90;

// tall: metres; wide: how far the ice spreads for each metre it is tall. Its shadow needs both.
const BERGS = [
  { model: 'bergTabular', count: 26, tall: [30, 62], wide: 1.9, room: 3.4 },
  { model: 'bergWedge', count: 26, tall: [28, 66], wide: 1.3, room: 2.6 },
  { model: 'bergPinnacle', count: 30, tall: [40, 92], wide: 0.9, room: 2 },
  { model: 'bergArch', count: 12, tall: [44, 86], wide: 0.5, room: 2.2 },
];

function shadowsOf({ model, wide }, berg) {
  const solid = { x: berg.x, z: berg.z, y: 0, radius: berg.size * wide, tall: berg.size };
  if (model !== 'bergArch') {
    return [solid];
  }

  return [-berg.size, berg.size].map((aside) => ({
    ...solid,
    x: berg.x + Math.cos(berg.turn) * aside,
    z: berg.z - Math.sin(berg.turn) * aside,
  }));
}

const kindOf = (model) => BERGS.find((kind) => kind.model === model);
const withShadow = (berg) => ({ ...berg, solids: shadowsOf(kindOf(berg.model), berg) });

const showpieces = SHOWPIECES.map(([model, x, deep, size, turn]) =>
  withShadow({ model, x, z: deep, y: 0, size, turn }),
);

function bergs({ shoreAt, random }) {
  const places = showpieces.map(({ model, x, z, size }) => ({
    x,
    z,
    reach: size * kindOf(model).room,
  }));
  const isClear = (spot, reach) =>
    places.every((other) => Math.hypot(other.x - spot.x, other.z - spot.z) > other.reach + reach);

  return BERGS.flatMap(({ model, count, tall, room }) =>
    scatterProps({
      random,
      count,
      tries: 6000,

      accept: ({ x, z }) => {
        const size = tall[0] + random() ** 1.6 * (tall[1] - tall[0]);
        const reach = size * room;
        if (shoreAt(x, z) > -reach * 0.9 || isLake({ x, z }) || !isClear({ x, z }, reach)) {
          return null;
        }

        places.push({ x, z, reach });

        return withShadow({ model, x, z, y: 0, turn: random() * TAU, size });
      },
    }),
  );
}

const growlers = ({ shoreAt, random }) =>
  scatterProps({
    random,
    count: 2600,
    tries: 60000,

    accept: ({ x, z }) => {
      const jam = 1 - Math.min(1, Math.max(0, glacierGap({ x, z })) / 700);
      if (shoreAt(x, z) > -14 || random() > 0.07 + jam * 0.5 || isLake({ x, z })) {
        return null;
      }

      return {
        model: random() < 0.5 ? 'growler' : 'growlerFlat',
        x,
        z,
        y: 0,
        turn: random() * TAU,
        size: 2.5 + random() ** 3 * 15,
      };
    },
  });

// Open water all across the front, or the glacier's own ice would stand in the cave's mouth.
const isOpenBefore = ({ x, z }, angle, shoreAt) =>
  [-70, -35, 0, 35, 70].every(
    (aside) =>
      shoreAt(
        x + Math.cos(angle) * aside - Math.sin(angle) * 34,
        z - Math.sin(angle) * aside - Math.cos(angle) * 34,
      ) < -8,
  );

function caves({ heightAt, shoreAt, random }) {
  const found = [];

  return scatterProps({
    random,
    count: 8,
    tries: 260000,

    accept: (spot) => {
      const shore = shoreAt(spot.x, spot.z);
      if (shore > -4 || shore < -16 || glacierGap(spot) > -60) {
        return null;
      }

      const { tall, angle } = highestBank(spot, 40, heightAt);
      const isAlone = found.every(({ x, z }) => Math.hypot(x - spot.x, z - spot.z) > 760);
      if (tall < 46 || !isAlone || !isOpenBefore(spot, angle, shoreAt)) {
        return null;
      }

      found.push(spot);
      const place = { x: spot.x - Math.sin(angle) * 20, z: spot.z - Math.cos(angle) * 20 };

      return { model: 'iceCave', ...place, y: 0, turn: angle + Math.PI, size: Math.min(tall, 84) };
    },
  });
}

export const iceProps = (land) => [
  ...showpieces,
  ...bergs(land),
  ...growlers(land),
  ...caves(land),
];
