import { BREAKABLE_KINDS } from '../../data/lake-hazards.js';

const HURT_SHAPES = {
  down: [12, 8, 24, 8],
  getup: [12, 8, 24, 8],
  juggle: [8, 26, 16, 24],
  dash: [6, 16, 12, 16],
};
const STANDING_SHAPE = [6, 32, 12, 32];

export function attackBox(fighter, hitbox) {
  const scale = fighter.scale;
  const left =
    fighter.facing > 0
      ? fighter.x + hitbox[0] * scale
      : fighter.x - (hitbox[0] + hitbox[2]) * scale;

  return {
    x: left,
    y: fighter.y + hitbox[1] * scale,
    width: hitbox[2] * scale,
    height: hitbox[3] * scale,
  };
}

// a boss's own art sets how far its shared swings reach (`reach` in its type), so a blow lands
// where its weapon is drawn
export const hitboxOf = (fighter, move) => fighter.def?.reach?.[move.id] ?? move.hitbox;

export const swingBox = (fighter, move = fighter.move) =>
  attackBox(fighter, hitboxOf(fighter, move));

// a boss dug into the ground, or dissolved into sand, is out of every reach until it is back
export function isOutOfReach(fighter) {
  const move = fighter.state === 'attack' && fighter.move;
  const span = move && (move.underground ?? move.vanish);

  return Boolean(span) && fighter.moveTime >= span[0] && fighter.moveTime < span[1];
}

// one that stretches out in a move can be struck there as well: `reachesOut` of the move, as [from,
// until, shape]
function reachedShape({ state, move, moveTime }) {
  const [from, until, shape] = (state === 'attack' && move?.reachesOut) || [];

  return moveTime >= from && moveTime <= until ? shape : null;
}

// one whose parts stand far apart is struck on the one a blow reaches; who only aims at him gets the nearest
const partMet = (parts, area) =>
  (area && parts.find((box) => overlaps(area, box))) ?? parts[0] ?? null;

export function hurtBox(fighter, area = null) {
  if (fighter.removed || fighter.state === 'ko' || fighter.surfacing > 0 || isOutOfReach(fighter)) {
    return null;
  }

  return fighter.parts ? partMet(fighter.parts, area) : bodyBox(fighter);
}

function bodyBox(fighter) {
  const [left, top, width, height] =
    HURT_SHAPES[fighter.state] || reachedShape(fighter) || fighter.def?.hurtShape || STANDING_SHAPE;
  const scale = fighter.scale;
  // a body drawn off its feet (a scorpion's tail behind her) is measured facing right
  const behind = fighter.facing < 0 ? width - left : left;

  return {
    x: fighter.x - behind * scale,
    y: fighter.y - top * scale,
    width: width * scale,
    height: height * scale,
  };
}

export function overlaps(first, second) {
  return (
    first.x < second.x + second.width &&
    first.x + first.width > second.x &&
    first.y < second.y + second.height &&
    first.y + first.height > second.y
  );
}

export function overlapCenter(first, second) {
  return {
    x: (Math.max(first.x, second.x) + Math.min(first.x + first.width, second.x + second.width)) / 2,
    y:
      (Math.max(first.y, second.y) + Math.min(first.y + first.height, second.y + second.height)) /
      2,
  };
}

export function breakableBox({ x, y, kind }) {
  const { halfWidth, height } = BREAKABLE_KINDS[kind];

  return { x: x - halfWidth, y: y - height, width: halfWidth * 2, height };
}

export function crateBox(crate) {
  if (crate.kind) {
    return breakableBox(crate);
  }

  return { x: crate.x - 8, y: crate.y - 15, width: 16, height: 15 };
}

export function knifeBox(knife) {
  return { x: knife.x - 5, y: knife.y - 4, width: 10, height: 8 };
}
