const KIND = /^[a-z]{1,12}$/;
const MAX_STATE_NUMBERS = 16;
const MAX_EVENT_NUMBERS = 12;
const LAST_PILOT = 17;
const SETTING_BOUNDS = {
  map: [0, 15],
  maps: [1, 16],
  bots: [0, 7],
  level: [0, 2],
  seconds: [60, 900],
  goal: [1, 99],
};

const isWhole = (value, min, max) => Number.isInteger(value) && value >= min && value <= max;

const isPilot = (value) => isWhole(value, 1, LAST_PILOT);

const isNumbers = (list, max) =>
  Array.isArray(list) && list.length <= max && list.every(Number.isFinite);

function readSet(message) {
  const given = Object.keys(SETTING_BOUNDS).filter((name) => message[name] !== undefined);
  const fits = given.every((name) => isWhole(message[name], ...SETTING_BOUNDS[name]));

  return fits
    ? { type: 'set', settings: Object.fromEntries(given.map((name) => [name, message[name]])) }
    : null;
}

function readState({ id, s }) {
  return isPilot(id) && isNumbers(s, MAX_STATE_NUMBERS) ? { type: 'state', id, s } : null;
}

function readEvent({ id, kind, n, to }) {
  const fits =
    isPilot(id) &&
    typeof kind === 'string' &&
    KIND.test(kind) &&
    isNumbers(n, MAX_EVENT_NUMBERS) &&
    (to === undefined || isPilot(to));

  return fits ? { type: 'event', id, kind, n, to } : null;
}

function readDown({ id, by }) {
  return isPilot(id) && isWhole(by, 0, LAST_PILOT) ? { type: 'down', id, by } : null;
}

const READERS = {
  look: ({ look }) => (isWhole(look, 0, 15) ? { type: 'look', look } : null),
  ready: ({ ready }) => (typeof ready === 'boolean' ? { type: 'ready', ready } : null),
  set: readSet,
  start: () => ({ type: 'start' }),
  again: () => ({ type: 'again' }),
  state: readState,
  event: readEvent,
  down: readDown,
  ping: ({ t }) => (Number.isFinite(t) ? { type: 'ping', t } : null),
};

function readJson(raw) {
  try {
    return JSON.parse(String(raw));
  } catch {
    return null;
  }
}

// Every message is rebuilt from the fields its type has, so nothing else a page put in is passed on
export function readArenaMessage(raw) {
  const message = readJson(raw);

  return Object.hasOwn(READERS, message?.type) ? READERS[message.type](message) : null;
}
