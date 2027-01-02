import { knockOut } from '../../../../src/sim/combat/knock-out.js';
import { heroesOf } from '../../../../src/sim/coop/heroes.js';
import { startMove } from '../../../../src/sim/fighters/actions.js';
import { tick } from '../../../../src/sim/tick.js';
import { pressAction, releaseAction } from '../../../../../../packages/input/src/actions.js';
import { meetBoss, stand } from './meet-boss.js';

// a hero this low gets all his health back, unless the scene is to show him fall
const LOW = 30;
const ANGRY_SHARE = 0.45;

const inputOf = (game, i) => (i ? game.coop.input : game.input);

// `keys`: [action, from, until] of the scene's ticks; until left out, it is a tap
function useKeys(game, keys, time) {
  keys.forEach(([action, from, until = from + 1, who = 0]) => {
    const input = inputOf(game, who);
    if (time === from) {
      pressAction(input, action, false);
    }

    if (time === until) {
      releaseAction(input, action);
    }
  });
}

function healLow(game) {
  heroesOf(game)
    .filter(({ hp }) => hp < LOW)
    .forEach((hero) => (hero.hp = hero.maxHp));
}

function calmDown(game) {
  Object.assign(game, { projectiles: [], particles: [], effects: [], floaters: [], banner: null });
  Object.assign(game.camera, { shakeTime: 0, shakeAmount: 0 });
}

function placeAll({ game, left }, { hero = 200, second, from = 290, angry, move, ready }) {
  const { boss } = game;
  const [player, partner] = heroesOf(game);
  calmDown(game);
  stand(game, player, left + hero);
  if (partner) {
    stand(game, partner, left + (second ?? hero - 30));
  }

  boss.x = left + from;
  player.facing = boss.x > player.x ? 1 : -1;
  boss.hp = angry ? boss.maxHp * ANGRY_SHARE : boss.maxHp;
  boss.duel.roused = Boolean(angry);
  heroesOf(game).forEach((one) => (one.hp = one.maxHp));
  ready?.(game);
  startMove(game, boss, move);
}

export function beat(game) {
  game.boss.hp = 0;
  knockOut(game, game.boss, 1);
}

export function openScene(lab, scene) {
  const fight = meetBoss(lab.boss, scene);
  const { game } = fight;
  if (!scene.entrance) {
    placeAll(fight, scene);
  } else if (scene.hero) {
    stand(game, game.player, fight.left + scene.hero);
  }

  let time = 0;

  function step() {
    useKeys(game, scene.keys ?? [], time);
    (scene.then ?? []).filter(([at]) => at === time).forEach(([, act]) => act(game));
    tick(game);
    // the words that teach the keys would lie over the fight
    game.hint = null;
    if (!scene.mortal) {
      healLow(game);
    }

    time++;
  }

  return { ...fight, step };
}
