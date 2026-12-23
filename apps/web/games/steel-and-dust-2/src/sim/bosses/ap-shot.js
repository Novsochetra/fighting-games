// what she looses strikes nobody by itself: its kind's rules say where and when (hazards/ap-rules.js)
export function loose(game, boss, { kind, x, y, ...own }) {
  const shot = {
    kind,
    x,
    y,
    direction: boss.facing,
    speed: 0,
    side: boss.side,
    time: 0,
    damage: 0,
    hitTargets: new Set(),
    ...own,
  };
  game.projectiles.push(shot);

  return shot;
}
