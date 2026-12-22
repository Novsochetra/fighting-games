import { isCursing } from './canopic-jars.js';

// the eye hangs this high over the hero's feet
export const CURSE_OVER_HEAD = 46;

// the sun's eye hangs over the cursed hero's head, counting down till the curse burns
export function markCurse(game, boss, hero) {
  game.projectiles.push({
    kind: 'curseMark',
    hero,
    x: hero.x,
    y: hero.y,
    direction: 1,
    speed: 0,
    side: boss.side,
    time: 0,
    damage: 0,
    left: 0,
    owner: boss,
    hitTargets: new Set(),
  });
}

export function followHero(game, mark) {
  const { owner, hero } = mark;
  Object.assign(mark, { x: hero.x, y: hero.y });
  mark.dead = !isCursing(owner);
  mark.left = mark.dead ? 0 : owner.move.curse.releaseAt - owner.moveTime;
}
