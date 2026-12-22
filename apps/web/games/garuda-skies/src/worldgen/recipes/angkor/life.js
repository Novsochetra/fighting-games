import { TAU } from '../../../lib/scalar.js';
import { anywhere, around, highestBank, scatterProps } from '../seek.js';
import { LEAPS } from './falls.js';
import { isWild, palms } from './palms.js';
import { roadGap } from './places.js';
import { FALLS, VILLAGES } from './plan.js';
import { riverGap } from './rivers.js';
import { ROADS } from './roads.js';

function villages(land) {
  const { random, heightAt, shoreAt } = land;

  return VILLAGES.flatMap((village) =>
    Array.from({ length: 34 }, () => around(village, 160, random))
      .filter(({ x, z }) => {
        const gap = roadGap(x, z);

        return gap > 8 && shoreAt(x, z) > 14 && isWild(x, z) && heightAt(x, z) < 30;
      })
      .map(({ x, z }) => ({
        model: 'hut',
        x,
        z,
        y: heightAt(x, z) + 2.4,
        turn: (Math.floor(random() * 4) * TAU) / 4 + random() * 0.3,
        size: 1.5 + random() * 0.5,
      })),
  );
}

function bridges({ heightAt }) {
  return ROADS.flatMap(({ from, upto }) => {
    const long = Math.hypot(upto[0] - from[0], upto[1] - from[1]);
    const spots = Array.from({ length: Math.floor(long / 6) }, (_, i) => {
      const share = (i * 6) / long;
      const x = from[0] + (upto[0] - from[0]) * share;
      const deep = from[1] + (upto[1] - from[1]) * share;

      return { x, z: deep, gap: riverGap(x, deep) };
    });

    return spots
      .filter(
        ({ gap }, i) =>
          gap < 0 && gap <= (spots[i - 1]?.gap ?? 0) && gap < (spots[i + 1]?.gap ?? 0),
      )
      .map(({ x, z }) => ({
        model: 'bridge',
        x,
        z,
        y: Math.max(heightAt(x, z), 0) + 8,
        turn: Math.atan2(-(upto[1] - from[1]), upto[0] - from[0]),
      }));
  });
}

const greatFalls = () =>
  FALLS.flatMap(({ x, z }) =>
    LEAPS.flatMap(({ back, foot, top }) =>
      [-0.26, -0.1, 0.07, 0.22].map((share) => ({
        model: 'fall',
        x: x + share * (top - foot) + (back ? 3 : 0),
        z: z + back + 1,
        y: foot,
        turn: TAU / 2,
        size: top - foot,
      })),
    ),
  );

const falls = ({ heightAt, shoreAt, random }) =>
  scatterProps({
    random,
    count: 14,
    tries: 120000,

    accept: (spot) => {
      const shore = shoreAt(spot.x, spot.z);
      if (shore > -7 || shore < -14) {
        return null;
      }

      const { tall, angle } = highestBank(spot, 42, heightAt);
      const lip = { x: spot.x + Math.sin(angle) * 40, z: spot.z + Math.cos(angle) * 40 };

      return tall > 74
        ? { model: 'fall', ...lip, y: 0, turn: angle + Math.PI, size: Math.min(tall, 170) }
        : null;
    },
  });

const boats = ({ shoreAt, random }) =>
  Array.from({ length: 6000 }, () => anywhere(random))
    .filter(({ x, z }) => shoreAt(x, z) < -60 && random() < 0.16)
    .map(({ x, z }) => ({ model: 'boat', x, z, y: 0.1, turn: random() * TAU, size: 0.9 }));

export const life = (land) => [
  ...palms(land),
  ...villages(land),
  ...bridges(land),
  ...greatFalls(),
  ...falls(land),
  ...boats(land),
];
