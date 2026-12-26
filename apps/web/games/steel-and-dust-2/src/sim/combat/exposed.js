// what strikes one who is out of breath counts double: the whole of a move, or the parts of it that
// `opens` names as [from, until]
export function isExposed({ move, moveTime }) {
  const isOpen = ([from, until]) => moveTime >= from && moveTime <= until;

  return Boolean(move?.exposed || move?.opens?.some(isOpen));
}

// a blow on one who rests, or stands open between the beats of an overload, rings out and is written
// large
export const ringsOut = (target) =>
  isExposed(target) && Boolean(target.move.leant || target.move.opens);
