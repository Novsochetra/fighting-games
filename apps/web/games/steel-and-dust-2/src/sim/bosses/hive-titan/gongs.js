import { FX_COLORS } from '../../../art/fx-colors.js';
import { overlaps, swingBox } from '../../combat/boxes.js';
import { heroNear, heroesOf } from '../../coop/heroes.js';
import { startMove } from '../../fighters/actions.js';
import { shake } from '../../fx/camera-fx.js';
import { addRing } from '../../fx/effects.js';
import { addSparks } from '../../fx/particles.js';

const FIRST_READY = 660;
const READY_AGAIN = 1260;
// how high its middle hangs over the floor, and the front of gong and plinth that a blow may strike
export const GONG_UP = 33;
const FRONT = { half: 15, tall: 46 };

const frontOf = ({ x }, floor) => ({
  x: x - FRONT.half,
  y: floor - FRONT.tall,
  width: FRONT.half * 2,
  height: FRONT.tall,
});

// the one further from the hero, so that to have it is a choice
function wakeGong(game, duel) {
  duel.gongAt ??= duel.time + FIRST_READY;
  if (duel.gongs.some(({ ready }) => ready) || duel.time < duel.gongAt || !duel.gongs.length) {
    return;
  }

  const { x } = heroNear(game, duel.face.x);
  const [far] = [...duel.gongs].sort(
    (first, second) => Math.abs(second.x - x) - Math.abs(first.x - x),
  );
  far.ready = true;
  game.io.sfx('hiveTitanGlint', false, { x: far.x });
}

const isSwinging = (hero) => hero.state === 'attack' && hero.hitboxActive && Boolean(hero.move);

export function soundGong(game, duel, gong) {
  const at = { x: gong.x, y: duel.floor - GONG_UP };
  gong.struckAt = duel.time;
  addRing(game, { ...at, color: FX_COLORS.gazeGold, big: true });
  addSparks(game, { ...at, count: 12, color: FX_COLORS.gazeGold, speed: 3 });
  shake(game, 3, 12);
  game.io.sfx('hiveTitanGong', false, { x: gong.x });
}

function strikeGong(game, boss, gong) {
  const { duel } = boss;
  if (!gong.ready || boss.move.deaf) {
    gong.struckAt = duel.time;
    gong.dull = true;
    game.io.sfx('hiveTitanDull', false, { x: gong.x });

    return;
  }

  soundGong(game, duel, gong);
  Object.assign(gong, { ready: false, dull: false });
  duel.gongAt = duel.time + READY_AGAIN;
  startMove(game, boss, 'hiveTitanStunned');
}

export function updateGongs(game, boss) {
  const { duel } = boss;
  wakeGong(game, duel);
  for (const hero of heroesOf(game).filter(isSwinging)) {
    const blow = swingBox(hero);
    for (const gong of duel.gongs) {
      const again =
        gong.by === hero.move && gong.struckAt !== null && duel.time - gong.struckAt < 30;
      if (!again && overlaps(blow, frontOf(gong, duel.floor))) {
        gong.by = hero.move;
        strikeGong(game, boss, gong);
      }
    }
  }
}
