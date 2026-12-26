import { HEAVY_ART } from '../../art/heavy-fx/index.js';
import { casting } from './recolour.js';

const COOLS_AT = 6;

const castings = Object.fromEntries(
  Object.entries(HEAVY_ART)
    .filter(([, { statue }]) => statue)
    .map(([heroId, { statue }]) => [
      heroId,
      {
        fresh: casting(`${heroId}Fresh`, statue.fresh),
        cooled: casting(`${heroId}Cooled`, statue.cooled),
      },
    ]),
);

export function statueInks(heroId, { life }) {
  const { fresh, cooled } = castings[heroId];

  return life > COOLS_AT ? fresh : cooled;
}
