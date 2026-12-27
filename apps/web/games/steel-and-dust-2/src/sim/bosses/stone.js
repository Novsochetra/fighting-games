// a guardian lion turned to stone, or a boss gone where nothing follows him, is out of harm between
// these ticks of its move (`asStone`)
export function isStone(fighter) {
  const span = fighter.state === 'attack' && fighter.move?.asStone;

  return Boolean(span) && fighter.moveTime >= span[0] && fighter.moveTime < span[1];
}
