import { TILE } from '../../../config.js';
import { TAU } from '../../../lib/scalar.js';
import { scatterProps } from '../seek.js';
import { isField, paddyAt } from './fields.js';
import { inside, roadGap, sitesNear } from './places.js';
import { GREAT, SITES } from './plan.js';
import { ROADS } from './roads.js';

export const isWild = (x, deep) =>
  !sitesNear(x, deep).some((site) => inside(site, site.outer, x, deep) > -40);

const palmAt = ({ heightAt, random }, x, deep) => ({
  model: 'sugarPalm',
  x,
  z: deep,
  y: heightAt(x, deep) - 0.3,
  turn: random() * TAU,
  size: 0.8 + random() * 0.45,
});

function palmsRound(land, { x, z }, [halfX, halfZ], step) {
  const { random, shoreAt } = land;
  const palms = [];
  const total = (halfX + halfZ) * 4;

  for (let along = 0; along < total; along += step * (0.6 + random() * 0.8)) {
    const side = along % (total / 2);
    const isLong = side < halfX * 2;
    const sign = along < total / 2 ? 1 : -1;
    const spotX = x + sign * (isLong ? side - halfX : halfX) + (random() - 0.5) * 8;
    const spotZ = z + sign * (isLong ? halfZ : side - halfX * 2 - halfZ) + (random() - 0.5) * 8;
    if (shoreAt(spotX, spotZ) > 5) {
      palms.push(palmAt(land, spotX, spotZ));
    }
  }

  return palms;
}

const moatPalms = (land) =>
  SITES.filter(({ kind }) => kind !== 'ruin' && kind !== 'pyramid').flatMap((site) => {
    const { outer, inner, kind } = site;
    const far = outer.map((half) => half + 17);
    const near = inner.map((half) => half - 15);

    return kind === 'lake'
      ? palmsRound(land, site, far, 70)
      : [...palmsRound(land, site, far, 40), ...palmsRound(land, site, near, 44)];
  });

const lawnPalms = (land) => {
  const [great] = SITES;

  return scatterProps({
    random: land.random,
    count: 150,
    tries: 40000,

    accept: ({ x, z }) => {
      const depth = inside(great, great.inner, x, z);
      const isTemple = Math.abs(x - GREAT.x) < 262 && Math.abs(z - GREAT.z) < 240;
      const isWalk = Math.abs(z - GREAT.z) < 24 || Math.abs(x - GREAT.x) < 20;
      const isOpenLawn = depth > 50 && !isTemple && !isWalk && land.shoreAt(x, z) > 14;

      return isOpenLawn && Math.abs(x - great.x + 534) > 40 ? palmAt(land, x, z) : null;
    },
  });
};

const fieldPalms = (land) =>
  scatterProps({
    random: land.random,
    count: 1500,
    tries: 60000,

    accept: ({ x, z }) => {
      const isBund = isField(x / TILE, z / TILE) && paddyAt(x / TILE, z / TILE).bund < 5;

      return isBund && isWild(x, z) && roadGap(x, z) > 4 && land.shoreAt(x, z) > 8
        ? palmAt(land, x, z)
        : null;
    },
  });

function roadPalms(land) {
  const { random, shoreAt } = land;

  return ROADS.flatMap(({ from, upto, wide }) => {
    const long = Math.hypot(upto[0] - from[0], upto[1] - from[1]);
    const ahead = [(upto[0] - from[0]) / long, (upto[1] - from[1]) / long];

    return Array.from({ length: Math.floor(long / 46) }, (_, i) => {
      const place = (i + random()) * 46;
      const aside = (wide + 5 + random() * 3) * (random() < 0.5 ? -1 : 1);

      return [
        from[0] + ahead[0] * place - ahead[1] * aside,
        from[1] + ahead[1] * place + ahead[0] * aside,
      ];
    })
      .filter(([x, deep]) => shoreAt(x, deep) > 8 && isWild(x, deep) && random() < 0.7)
      .map(([x, deep]) => palmAt(land, x, deep));
  });
}

export const palms = (land) => [
  ...moatPalms(land),
  ...lawnPalms(land),
  ...fieldPalms(land),
  ...roadPalms(land),
];
