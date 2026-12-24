const LIFT = 2.2;
const FALL = -9.8;

const spread = (random, reach) => (random() - 0.5) * 2 * reach;
const around = (at, random, reach) => at.map((value) => value + spread(random, reach));
const along = (up, speed, random, reach) => up.map((part) => part * speed + spread(random, reach));

export const bubbleFrom = (at, up, random) => ({
  at: around(at, random, 0.18),
  speed: along(up, 1 + random(), random, 0.35),
  size: 0.03 + random() * 0.07,
  age: 0,
  life: 1.6 + random() * 1.6,
  isBubble: true,
});

const dropFrom = (at, up, strength, random) => ({
  at: around(at, random, 0.4),
  speed: along(up, strength * (0.5 + random()), random, strength * 0.45),
  size: 0.05 + random() * 0.09,
  age: 0,
  life: 0.7 + random() * 0.6,
  isBubble: false,
});

export function splashFrom(at, up, strength, random) {
  const count = Math.round(14 + strength * 5);

  return Array.from({ length: count }, () => dropFrom(at, up, strength, random));
}

const distanceFromCore = (at) => Math.hypot(...at);

function moved(drop, up, dt) {
  const pull = drop.isBubble ? LIFT : FALL;
  const speed = drop.speed.map((value, axis) => value + up[axis] * pull * dt);

  return {
    ...drop,
    speed,
    at: drop.at.map((value, axis) => value + speed[axis] * dt),
    age: drop.age + dt,
  };
}

const isAlive = (drop, sea) =>
  drop.age < drop.life && !(drop.isBubble && distanceFromCore(drop.at) > sea);

export const moveDrops = (drops, { up, sea, dt }) =>
  drops.map((drop) => moved(drop, up, dt)).filter((drop) => isAlive(drop, sea));
