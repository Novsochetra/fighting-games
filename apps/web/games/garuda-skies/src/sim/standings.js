export const standingsOf = (seats) =>
  [...seats].sort(
    (first, second) =>
      second.points - first.points || first.downs - second.downs || first.id - second.id,
  );

export const leaderOf = (seats) => standingsOf(seats)[0];

// The live service names the winner of an online match, so this must rank as it does.
export function winnerOf(seats) {
  const [best, next] = standingsOf(seats);
  const isLevel = best.points === next?.points && best.downs === next?.downs;

  return best.points > 0 && !isLevel ? best.id : 0;
}

export const placeOf = (seats, seat) => standingsOf(seats).indexOf(seat) + 1;

const ENDINGS = ['th', 'st', 'nd', 'rd'];

export const ordinal = (place) => {
  const isTeen = place % 100 > 10 && place % 100 < 14;

  return `${place}${(!isTeen && ENDINGS[place % 10]) || 'th'}`;
};
