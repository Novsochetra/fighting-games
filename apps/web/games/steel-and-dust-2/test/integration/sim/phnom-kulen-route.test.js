import { describe, expect, it } from 'vitest';
import { climb, onDesign, startOnRow, walkAlong } from '../../support/design-walker.js';
import { KULEN_ROUTES } from '../../support/kulen-routes.js';

describe.each(KULEN_ROUTES)('$label on foot', ({ place, ways, climbs }) => {
  it.each(ways)('leads along %s', (_, ...way) => {
    const [from, to, row, reach, [highest, lowest]] = way;
    const { game, hero, at } = onDesign('phnomKulen', place);
    startOnRow(game, at(from), row);

    expect(walkAlong(game, at(to), reach)).toEqual({ passed: true, highest, lowest });
    expect(hero.hp).toBe(hero.maxHp);
  });

  it.each(climbs)('lets one jump %s', (_, [column, row], [from, toward], to) => {
    const { game, at } = onDesign('phnomKulen', place);
    startOnRow(game, at(column), row);

    expect(climb(game, [[at(from), at(toward)]])).toBe(to);
  });
});
