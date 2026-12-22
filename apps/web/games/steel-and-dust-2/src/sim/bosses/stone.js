// a guardian lion turned to stone is out of harm between these ticks of its move (`asStone`)
export function isStone(fighter) {
  const span = fighter.state === 'attack' && fighter.move?.asStone;

  return Boolean(span) && fighter.moveTime >= span[0] && fighter.moveTime < span[1];
}
