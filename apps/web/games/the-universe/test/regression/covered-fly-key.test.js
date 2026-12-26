import { describe, expect, it } from 'vitest';
import { EXPLORER } from '../../src/data/skins/explorer.js';

// an iPhone held sideways in Safari, with its row of tabs, leaves the game this little room
const ROOM = { width: 740, height: 258 };
const SHIP_KEYS = ['boost', 'noseUp', 'noseDown'];
const ICONS = { fromRight: 160, bottom: 52 };
const VIEW = { fromRight: 82, bottom: 103 };
const WORLDS = { fromRight: ROOM.width, bottom: 98 };

const isUnder =
  ({ at, size }) =>
  ({ fromRight, bottom }) =>
    at.dx + size / 2 > -fromRight && ROOM.height + at.dy - size / 2 < bottom;

const covered = (isWanted, buttons) =>
  EXPLORER.layouts.landscape.items
    .filter(({ id, kind }) => kind === 'button' && isWanted(id))
    .filter((key) => buttons.some(isUnder(key)))
    .map(({ id }) => id);

describe('the keys of a phone held sideways in a low browser', () => {
  it('stand clear of the buttons at the top on foot', () => {
    expect(covered((id) => !SHIP_KEYS.includes(id), [ICONS, VIEW])).toEqual([]);
  });

  it('stand clear of the list of worlds in the ship', () => {
    expect(covered((id) => SHIP_KEYS.includes(id), [ICONS, WORLDS])).toEqual([]);
  });
});
