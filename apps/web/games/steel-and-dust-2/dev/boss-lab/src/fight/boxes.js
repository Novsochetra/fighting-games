import { hurtBox, swingBox } from '../../../../src/sim/combat/boxes.js';
import { isExposed } from '../../../../src/sim/combat/exposed.js';
import { heroesOf } from '../../../../src/sim/coop/heroes.js';
import { SHOT_RULES } from '../../../../src/sim/hazards/shot-rules.js';

const shotsOf = (game) =>
  game.projectiles.map((shot) => {
    const rule = SHOT_RULES[shot.kind];
    const isLive = rule?.armed?.(shot) ?? true;

    return rule && { kind: isLive ? 'blow' : 'waits', box: rule.area(shot) };
  });

const swingsOf = (game) =>
  heroesOf(game)
    .filter(({ hitboxActive, move }) => hitboxActive && move?.hitbox)
    .map((hero) => ({ kind: 'swing', box: swingBox(hero) }));

export function boxesOf(game, blowsOf) {
  const { boss } = game;
  const all = [
    { kind: isExposed(boss) ? 'open' : 'boss', box: hurtBox(boss) },
    ...heroesOf(game).map((hero) => ({ kind: 'hero', box: hurtBox(hero) })),
    ...shotsOf(game),
    ...swingsOf(game),
    ...blowsOf(boss).map((box) => ({ kind: 'blow', box })),
  ];

  return all
    .filter((one) => one?.box)
    .map(({ kind, box }) => ({ kind, box: { ...box, x: box.x - Math.round(game.camera.x) } }));
}
