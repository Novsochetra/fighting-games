const TRAIL_LIFE = 9;
const FAN = [
  { away: 34, life: 3 },
  { away: 23, life: 5 },
  { away: 12, life: 8 },
];
const FAN_SPEED = 1.2;

const shadowOf = (player, sprite, life) => ({
  x: player.x,
  y: player.y,
  facing: player.facing,
  sprite,
  life,
  statue: true,
  crisp: true,
});

export function leaveUltShadow(player, { sprite = player.ultFrame, ...place } = {}) {
  player.afterimages.push({ ...shadowOf(player, sprite, TRAIL_LIFE), ...place });
}

// his shadows open out behind him on both sides as he stands, in his own frame with nothing painted
// round it (`sprite`); the far ones are dimmer (render/fighters/afterimages.js), and each tick lays
// the fan anew
export function openShadowFan(player, time, sprite) {
  player.afterimages = FAN.flatMap(({ away, life }) => {
    const out = Math.min(away, time * FAN_SPEED);

    return [-1, 1].map((side) => {
      const shadow = shadowOf(player, sprite, life);

      return { ...shadow, x: player.x + side * out };
    });
  });
}
