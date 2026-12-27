// a boss with moves he `opensWith` (in his kit) never plays one move twice running: after a blow up close, and
// when he is up off his knee, he owes the hero a skill. Those he opens with are each shown before he turns
const NEVER = -1;

const shownAt = (boss, id) => boss.ai?.kit?.shownAt?.[id] ?? NEVER;

export const hasShown = (boss, id) => shownAt(boss, id) !== NEVER;

// worn to the first share he is held at (held.js), he leaves out what he has not shown yet: he would only
// stand there and be struck for nothing
const isPressed = ({ hp, maxHp }, { holds }) => Boolean(holds) && hp <= maxHp * holds[0].at;

export const owesOpening = (boss, kit) =>
  Boolean(kit.opensWith?.some((id) => !hasShown(boss, id))) && !isPressed(boss, kit);

export function noteShown(game, { ai: { kit } }, id) {
  kit.shownAt = { ...kit.shownAt, [id]: game.tickCount };
}

export function noteMove(game, boss, id) {
  boss.ai.kit.last = id;
  noteShown(game, boss, id);
}

export function oweSkill(boss) {
  if (boss.ai?.kit) {
    boss.ai.kit.owesSkill = true;
  }
}

// of the moves he left the longest, or never showed, any
function longestLeft(boss, skills) {
  const since = Math.min(...skills.map(({ plays }) => shownAt(boss, plays)));
  const among = skills.filter(({ plays }) => shownAt(boss, plays) === since);

  return among[(Math.random() * among.length) | 0];
}

// the skill he owes: one he has to open with, or else one that is ready, or any but the last. `skills` are
// those of his kit, each with the move it `plays` now
export function skillOwed(game, boss, { kit, skills }) {
  const { last, readyAt } = boss.ai.kit;
  const others = skills.filter(({ plays }) => plays !== last);
  const opening = others.filter(
    ({ move, plays }) => kit.opensWith.includes(move) && !hasShown(boss, plays),
  );
  const ready = others.filter(({ move }) => game.tickCount >= (readyAt[move] ?? 0));

  return longestLeft(
    boss,
    [opening, ready, others].find(({ length }) => length > 0),
  );
}
