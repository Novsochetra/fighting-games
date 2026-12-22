// the strips are drawn at the scenery's own pixels, two to each of a hero's
const SCENERY = 2;

export function burst(game, { delay = 0, direction = 1, ...cloud }) {
  game.summons.push({ kind: 'burst', scale: SCENERY, direction, time: -delay, ...cloud });
}
