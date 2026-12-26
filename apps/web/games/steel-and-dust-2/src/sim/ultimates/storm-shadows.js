import { whirlFrame } from './storm-timing.js';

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

export function stormShadow(player) {
  player.afterimages.push(shadowOf(player, player.ultFrame, TRAIL_LIFE));
}

// his shadows open out behind him on both sides as the hook whirls, and turn it with him; the far
// ones are dimmer (render/fighters/afterimages.js), and each tick lays the fan anew
export function openFan(player, time) {
  const sprite = ['storm_shade', whirlFrame(time)];
  player.afterimages = FAN.flatMap(({ away, life }) => {
    const out = Math.min(away, time * FAN_SPEED);

    return [-1, 1].map((side) => {
      const shadow = shadowOf(player, sprite, life);

      return { ...shadow, x: player.x + side * out };
    });
  });
}
