import { describe, expect, it } from 'vitest';
import { captionsFor } from '../../src/sim/dawn-story.js';
import { galaxyAt, historyOf } from '../../src/sim/galaxy-history.js';
import { galaxiesAround, galaxyByKey, homeStar } from '../../src/sim/galaxy.js';
import { DEFAULTS } from '../../src/sim/universe.js';
import { allGalaxiesLight } from '../../src/view/dawn-timeline.js';
import { galaxyLooks } from '../../src/view/galaxy-looks.js';

const MOST_GUESTS = 200;
const home = galaxyByKey(DEFAULTS, homeStar(DEFAULTS).g);
const galaxies = galaxiesAround(DEFAULTS, home, 4);

const drawnAt = (now, mostGuests = MOST_GUESTS) =>
  galaxyLooks(galaxies, {
    stateOf: (galaxy) => galaxyAt(galaxy, now),
    spread: 1,
    ownKey: home.key,
    mostGuests,
  });
const shining = (now) => drawnAt(now).filter(({ light }) => light > 0).length;
const timeOf = (era) =>
  captionsFor({ isFirstStar: true }).find((caption) => caption.era === era).time;

describe('the galaxies the intro draws', () => {
  it('light up while the story says that galaxies are born', () => {
    const told = timeOf('Galaxies are born');
    const later = timeOf('Your galaxy forms');

    expect(shining(timeOf('First stars'))).toBe(0);
    expect(shining(later)).toBeGreaterThan(shining(told));
    expect(allGalaxiesLight(told)).toBe(1);
  });

  it('are the ones the map shows later, in the same places', () => {
    const placesAt = (now) =>
      drawnAt(now)
        .slice(0, galaxies.length)
        .map(({ key, at }) => [key, at]);

    expect(placesAt(600)).toEqual(placesAt(4000));
  });

  it('have the player’s own among them', () => {
    const own = drawnAt(600).filter((look) => look.own);

    expect(own.map(({ key }) => key)).toEqual([home.key]);
  });
});

describe('a galaxy that falls toward another', () => {
  const { crash } = historyOf(home);
  const pairAt = (now) => drawnAt(now).filter((look) => look.own);

  it('is drawn beside it until they crash', () => {
    const [galaxy, guest] = pairAt(crash.time - 600);

    expect(guest.at).not.toEqual(galaxy.at);
    expect(pairAt(crash.time)).toHaveLength(1);
  });

  it('is left out once there are as many as can be drawn', () => {
    expect(drawnAt(crash.time - 600, 0)).toHaveLength(galaxies.length);
  });
});
