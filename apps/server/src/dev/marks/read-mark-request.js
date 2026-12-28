const NAME = /^[A-Za-z0-9][A-Za-z0-9-]{0,60}$/;
// a mark's name goes to the checker's command line, so it never looks like one of its options
const MARK_ID = /^[A-Za-z0-9][\w.-]{0,199}$/;
const STATES = new Set(['open', 'fixed', 'fine']);
const MOST_WORDS = 2000;

const accepted = (value) => ({ ok: true, value });
const REFUSED = {
  ok: false,
  status: 400,
  message: 'That is not something the scene checker knows.',
};

const isName = (value) => typeof value === 'string' && NAME.test(value);
const isMarkId = (value) => typeof value === 'string' && MARK_ID.test(value);
const isText = (value, most) =>
  typeof value === 'string' && value.trim() !== '' && value.length <= most;

export function readScene({ game, scene } = {}) {
  return isName(game) && isName(scene) ? accepted({ game, scene }) : REFUSED;
}

export function readStateChange(body) {
  const { id, state } = body ?? {};
  const isChange = readScene(body ?? {}).ok && isMarkId(id) && STATES.has(state);

  return isChange ? accepted({ game: body.game, scene: body.scene, id, state }) : REFUSED;
}

export function readZone(body) {
  const { game, scene, zone } = body ?? {};

  return readScene({ game, scene }).ok && isName(zone) ? accepted({ game, scene, zone }) : REFUSED;
}

export function readCircle(body) {
  const { game, scene, zone, box, words } = body ?? {};
  const isBox = Array.isArray(box) && box.length === 4 && box.every(Number.isInteger);
  const isCircle = readZone(body).ok && isBox && isText(words, MOST_WORDS);

  return isCircle ? accepted({ game, scene, zone, box, words: words.trim() }) : REFUSED;
}
