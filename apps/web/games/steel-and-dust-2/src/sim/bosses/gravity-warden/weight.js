// how fast one climbs while he weighs next to nothing, once he is up under the clock
const CEILING = 92;
const HELD_BACK = 0.72;

// what all things weigh now: less in his ultimate alone, so it ends with it, however it ends
export function weightNow({ boss }) {
  const isInUltimate = boss?.state === 'attack' && boss.move?.bossUltimate;

  // another boss with a duel and an ultimate of his own sets no weight
  return (isInUltimate && boss.duel?.weight) || 1;
}

// the heroes' share of the fall, on their feet or thrown; one who lies beaten falls as ever
export function weightOn(game, fighter) {
  return fighter.side === 'player' && fighter.state !== 'ko' ? weightNow(game) : 1;
}

// up there no jump carries a light one out of the picture
export function holdUnderSky(game, fighter) {
  if (fighter.vy < 0 && fighter.y < CEILING && weightOn(game, fighter) < 1) {
    fighter.vy *= HELD_BACK;
  }
}
