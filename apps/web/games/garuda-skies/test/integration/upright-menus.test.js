import { describe, expect, it } from 'vitest';
import { DEFAULT_SETTINGS, SETTING_TABS } from '../../src/data/settings.js';
import { SCREENS } from '../../src/screens/index.js';
import { headlessMenu } from '../support/screen.js';
import { seatAt } from '../support/pilots.js';

const PHONES = [
  ['a small one', { width: 252, height: 440, isPhone: true }],
  ['a tall one', { width: 302, height: 620, isPhone: true }],
];

const pilot = (id) => ({ id, name: 'Morning Kingfisher', look: id - 1, ready: id === 2 });
const seats = Array.from({ length: 8 }, (_, i) => seatAt(i + 1));

const appWith = ({ mode = 'dogfight', tab = 0, ...rest } = {}) => ({
  settings: { ...DEFAULT_SETTINGS, name: 'Morning Kingfisher' },
  choices: { mode, tab, typed: 'AB', lastLook: 1, pilots: 12, isServerSilent: false },
  worlds: { current: {}, progress: 0.5, isReady: () => true },
  pictures: new Map(),
  keeper: { error: null },
  flights: { now: { match: { seats, winner: null }, you: seats[0] } },
  fullscreen: { supported: true, isActive: () => false, toggle: () => {} },
  mapId: () => 'tropical',
  room: null,
  ...rest,
});

const ROOM = {
  code: 'WWWWWW',
  you: 1,
  isMaker: () => true,
  clock: { now: () => 0 },
  now: {
    maker: 1,
    settings: { map: 0, bots: 3, level: 1, seconds: 240 },
    pilots: [1, 2].map(pilot),
  },
};

const PAGES = [
  ...['title', 'mode', 'map', 'hangar', 'online', 'code', 'help', 'pause', 'results'].map(
    (name) => [name, appWith()],
  ),
  ['map', appWith({ mode: 'free' })],
  ...SETTING_TABS.map((_, tab) => ['settings', appWith({ tab })]),
  ['lobby', appWith({ room: ROOM })],
];

function spotsOf(name, app, phone) {
  const menu = headlessMenu(phone);
  SCREENS[name].draw(menu, app);

  return menu.spots.filter(({ width }) => width < phone.width);
}

const isOver = (one, other) =>
  one.x < other.x + other.width &&
  other.x < one.x + one.width &&
  one.y < other.y + other.height &&
  other.y < one.y + one.height;

describe.each(PHONES)('every menu on a phone held upright, %s', (_, phone) => {
  const margin = 8;
  const isInside = ({ x, y, width, height }) =>
    Math.min(x, y, phone.width - x - width, phone.height - y - height) >= margin;

  it.each(PAGES)('%s keeps its buttons on the screen and apart', (name, app) => {
    const spots = spotsOf(name, app, phone);
    const crossed = spots.flatMap((one, i) =>
      spots
        .slice(i + 1)
        .filter((other) => isOver(one, other))
        .map(({ id }) => [one.id, id]),
    );

    expect(spots.filter((spot) => !isInside(spot))).toEqual([]);
    expect(crossed).toEqual([]);
  });
});
