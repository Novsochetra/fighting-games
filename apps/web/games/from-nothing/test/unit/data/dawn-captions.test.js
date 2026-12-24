import { describe, expect, it } from 'vitest';
import { DAWN_CAPTIONS } from '../../../src/data/dawn-captions.js';
import { eventsOf } from '../../../src/sim/galaxy-words.js';
import { galaxyByKey, homeStar } from '../../../src/sim/galaxy.js';
import { DEFAULTS } from '../../../src/sim/universe.js';

const timeOf = (era) => DAWN_CAPTIONS.find((caption) => caption.era === era).time;

describe('the story of the beginning', () => {
  it('tells of stars, then galaxies, then planets', () => {
    const times = DAWN_CAPTIONS.map(({ time }) => time);

    expect(times).toEqual(times.toSorted((one, other) => one - other));
    expect(timeOf('First stars')).toBeLessThan(timeOf('Galaxies are born'));
    expect(timeOf('Galaxies are born')).toBeLessThan(timeOf('Age of planets'));
  });

  it('shows the player’s galaxy as it gathers', () => {
    const [gathers, settles] = eventsOf(galaxyByKey(DEFAULTS, homeStar(DEFAULTS).g));

    expect(timeOf('Your galaxy forms')).toBeGreaterThan(gathers.t);
    expect(timeOf('Your galaxy forms')).toBeLessThan(settles.t);
  });

  it('names the galaxy, the star and how many planets it has', () => {
    const names = { galaxy: 'Sador galaxy', star: 'Ellon', planets: 8 };
    const titles = DAWN_CAPTIONS.map(({ title }) => title(names));

    expect(titles).toContain('This one is Sador galaxy');
    expect(titles).toContain('8 planets are born around Ellon');
  });
});
