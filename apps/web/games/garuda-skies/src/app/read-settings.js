import { readJson } from '../../../../packages/host/src/json-storage.js';
import { AIRCRAFT } from '../data/aircraft.js';
import { makeCallsign } from '../data/callsigns.js';
import { BOT_LEVELS } from '../data/rules.js';
import { DEFAULT_SETTINGS, SETTINGS_KEY } from '../data/settings.js';
import { WORLDS } from '../data/worlds.js';

const isShare = (value) => Number.isFinite(value) && value >= 0 && value <= 1;
const isWhole = (first, last) => (value) =>
  Number.isInteger(value) && value >= first && value <= last;
const isOneOf = (values) => (value) => values.includes(value);
const isSame = (known) => (value) => typeof value === typeof known;

const FITS = {
  effects: isShare,
  music: isShare,
  steering: isOneOf(['soft', 'normal', 'sharp']),
  quality: isOneOf(['auto', 'sharp', 'fast']),
  name: (value) => typeof value === 'string' && value !== '',
  look: isWhole(0, AIRCRAFT.length - 1),
  map: isWhole(0, WORLDS.length - 1),
  level: isWhole(0, BOT_LEVELS.length - 1),
  bots: isWhole(1, 5),
  view: isWhole(0, 2),
};

// What the browser kept may come from another version of the game: a value that does not fit now
// falls back to its default.
export function readSettings(storage) {
  const kept = readJson(storage, SETTINGS_KEY, {}) ?? {};
  const settings = Object.fromEntries(
    Object.entries(DEFAULT_SETTINGS).map(([label, normal]) => {
      const fits = FITS[label] ?? isSame(normal);

      return [label, fits(kept[label]) ? kept[label] : normal];
    }),
  );
  settings.name ??= makeCallsign();

  return settings;
}
