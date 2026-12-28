import { lastOf } from '../../../lib/lists.js';
import { heroNear } from '../../coop/heroes.js';
import { FACE_UP } from './duel.js';

// what of each strip of a hand takes a blow: [to the left of its middle, over the floor, width, height]
const HAND_BOXES = {
  hang: [18, 54, 36, 52],
  fist: [18, 48, 36, 48],
  palm: [27, 46, 54, 46],
  lean: [27, 38, 54, 38],
  limp: [25, 44, 50, 44],
  wall: [17, 54, 34, 54],
};
// his head, about the middle of his throat; it is only in reach while he bends over the terrace
const FACE_BOX = [30, 40, 60, 66];
const BENDS = 6;
// a hand that lies open comes before any other part, however far it is
const OPEN_FIRST = 1000;

const boxOf = ({ x, y }, [left, up, width, height]) => ({ x: x - left, y: y - up, width, height });

function boxesOf({ face, hands, comes, floor }) {
  if (comes) {
    return [];
  }

  const boxes = hands.map((hand) => ({ part: hand, ...boxOf(hand, HAND_BOXES[hand.frame[0]]) }));
  if (face.y >= floor - FACE_UP + BENDS) {
    boxes.push({ part: face, ...boxOf(face, FACE_BOX) });
  }

  return boxes;
}

const middleOf = ({ x, width }) => x + width / 2;

// the parts of him that can be struck, the nearest to the hero first: that one is where the game takes him to
// be, for whoever aims at him
export function placeParts(game, boss) {
  const { x: heroX } = heroNear(game, boss.x);
  const { struck } = boss.duel;
  const away = (box) =>
    Math.abs(middleOf(box) - heroX) - (struck.includes(box.part) ? OPEN_FIRST : 0);
  boss.parts = boxesOf(boss.duel).sort((first, second) => away(first) - away(second));
  const [nearest] = boss.parts;
  if (nearest) {
    boss.x = middleOf(nearest);
    boss.y = Math.min(boss.duel.floor, nearest.y + nearest.height);
  }
}

// which part a blow has just met, so only that one flashes: the one of his nearest to the last mark a hit left
export function markStruck(game, boss) {
  if (boss.hp >= (boss.duel.hpSeen ?? boss.maxHp)) {
    boss.duel.hpSeen = boss.hp;

    return;
  }

  Object.assign(boss.duel, { hpSeen: boss.hp, share: boss.hp / boss.maxHp });
  const marks = game.effects.filter(({ kind, time }) => kind === 'impact' && time < 14);
  const x = marks.length ? lastOf(marks).x : boss.x;
  const [met] = [...boss.parts].sort(
    (first, second) => Math.abs(middleOf(first) - x) - Math.abs(middleOf(second) - x),
  );
  boss.duel.met = met?.part ?? null;
}
