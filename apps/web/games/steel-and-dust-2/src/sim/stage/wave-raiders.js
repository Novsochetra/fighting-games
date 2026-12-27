const EASY = 0;

// a wave may bring more of them on every difficulty but Easy (`fromNormal`: its own `kinds` and `standing`)
const moreOf = ({ settings }, { fromNormal }) => (settings.difficulty === EASY ? {} : fromNormal);

export const kindsOf = (game, wave) => [...wave.kinds, ...(moreOf(game, wave)?.kinds ?? [])];

export const postsOf = (game, wave) => [
  ...(wave.standing ?? []),
  ...(moreOf(game, wave)?.standing ?? []),
];

// a boss waiting on his own ground is there the moment his zone is entered, or a while after if he
// sleeps there. A wave may keep its raiders further apart (`gaps`, the ticks each comes in after the
// one before him)
export const delayOf = (wave, i) => {
  if (wave.waitsAt !== undefined) {
    return wave.wakes ?? 1;
  }

  return wave.gaps?.[i] ?? (i === 0 ? 20 : 28);
};
