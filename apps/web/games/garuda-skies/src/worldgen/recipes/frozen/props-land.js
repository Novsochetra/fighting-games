import { CELL, TILE } from '../../../config.js';
import { TAU } from '../../../lib/scalar.js';
import { anywhere, around, scatterProps } from '../seek.js';
import { glacier, lake } from './courses.js';
import { HAMLETS } from './places.js';

const slopeAt = (heightAt, { x, z }) =>
  Math.hypot(
    heightAt(x + CELL * 2, z) - heightAt(x - CELL * 2, z),
    heightAt(x, z + CELL * 2) - heightAt(x, z - CELL * 2),
  ) /
  (CELL * 4);

const isIce = ({ x, z }) =>
  glacier('gap', x / TILE, z / TILE) < 30 || lake('gap', x / TILE, z / TILE) < 10;

// The forest is part of the land's own relief; seen from close by, real trees stand in it.
function pines({ heightAt, shoreAt, surfaceAt, random }) {
  const trees = [];

  const plant = (home) => {
    const spot = around(home, 50, random);
    const height = heightAt(spot.x, spot.z);
    if (shoreAt(spot.x, spot.z) > 10 && slopeAt(heightAt, spot) < 1.1 && !isIce(spot)) {
      trees.push({
        model: random() < 0.6 ? 'pine' : 'pineSnowed',
        ...spot,
        y: height - 0.5,
        turn: random() * TAU,
        size: 13 + random() * 17,
      });
    }
  };

  for (let i = 0; i < 60000; i++) {
    const home = anywhere(random);
    const height = heightAt(home.x, home.z);
    if (height > 4 && height < 300 && surfaceAt(home.x, home.z) - height > 6) {
      Array.from({ length: 4 }, () => plant(home));
    }
  }

  return trees;
}

const boulders = ({ heightAt, shoreAt, random }) =>
  scatterProps({
    random,
    count: 700,
    tries: 40000,

    accept: (spot) => {
      const shore = shoreAt(spot.x, spot.z);
      if (shore < -30 || shore > 14 || isIce(spot)) {
        return null;
      }

      const size = 2 + random() ** 3 * 11;
      const y = Math.max(heightAt(spot.x, spot.z), -1) - size * 0.2;

      return { model: 'boulder', ...spot, y, turn: random() * TAU, size };
    },
  });

const cabins = ({ heightAt, shoreAt, random }) =>
  HAMLETS.flatMap(([x, deep]) =>
    Array.from({ length: 22 }, () => around({ x, z: deep }, 115, random))
      .filter((spot) => shoreAt(spot.x, spot.z) > 14 && slopeAt(heightAt, spot) < 0.4)
      .map((spot) => ({
        model: 'cabin',
        ...spot,
        y: heightAt(spot.x, spot.z),
        turn: random() * TAU,
        size: 1.2 + random() * 0.6,
      })),
  );

const RING = Array.from({ length: 12 }, (_, i) => (i / 12) * TAU);

function lighthouses({ heightAt, shoreAt, random }) {
  const found = [];
  const isAlone = (spot) =>
    found.every((other) => Math.hypot(other.x - spot.x, other.z - spot.z) > 1800);
  const isPoint = ({ x, z }) =>
    RING.filter((angle) => shoreAt(x + Math.sin(angle) * 260, z + Math.cos(angle) * 260) < 0)
      .length > 7;

  return scatterProps({
    random,
    count: 5,
    tries: 60000,

    accept: (spot) => {
      const shore = shoreAt(spot.x, spot.z);
      const y = heightAt(spot.x, spot.z);
      const isLevel = y < 60 && slopeAt(heightAt, spot) < 0.7;
      if (shore < 10 || shore > 40 || !isLevel || !isAlone(spot) || !isPoint(spot)) {
        return null;
      }

      found.push(spot);

      return { model: 'lighthouse', ...spot, y, turn: random() * TAU, size: 1.5 };
    },
  });
}

export const landProps = (land) => [
  ...pines(land),
  ...boulders(land),
  ...cabins(land),
  ...lighthouses(land),
];
