import { starKind } from '../sim/galaxy.js';

const NAMED = 3;

export function bornWords(stars) {
  const newest = stars.at(-1);
  if (stars.length === 1) {
    return { text: `${newest.name} is born`, small: starKind(newest) };
  }

  const names = stars
    .slice(-NAMED)
    .reverse()
    .map(({ name }) => name);
  const others = stars.length - names.length;

  return {
    text: `${stars.length} stars are born`,
    small: others > 0 ? `${names.join(', ')} and ${others} more` : names.join(', '),
  };
}
