import { FX_COLORS } from '../../art/fx-colors.js';
import { activeEnd } from '../../data/moves/define-move.js';
import { heroNear } from '../coop/heroes.js';
import { shake } from '../fx/camera-fx.js';
import { addDust } from '../fx/particles.js';
import { fistAt } from './chain-fist.js';

const SPEED = 9;
// the frame his arm is up on as the hook leaves his hand
const THROWN_ON = 10;
// how far off a hook reaches brick hanging loose, and how near under it a hero has to be
const REACH = 150;
const UNDER = 30;

export function looseBlockOver(game, raider) {
  const hero = heroNear(game, raider.x);
  const from = (block) => Math.abs(block.x - hero.x);
  const near = (game.fallingBlocks ?? []).filter(
    (block) =>
      block.state === 'hanging' && from(block) <= UNDER && Math.abs(block.x - raider.x) <= REACH,
  );

  return near.reduce((best, block) => (best && from(best) <= from(block) ? best : block), null);
}

// with no brick left there he only shows his arm
export function hookBlock(game, raider, move) {
  const block = looseBlockOver(game, raider);
  if (!block) {
    raider.moveTime = activeEnd(move);
    return;
  }

  const fist = fistAt(raider, THROWN_ON);
  game.projectiles.push({
    kind: 'chainHook',
    ...fist,
    direction: raider.facing,
    speed: 0,
    owner: raider,
    block,
    state: 'up',
    side: raider.side,
    time: 0,
    damage: 0,
    hitTargets: new Set(),
  });
  game.io.sfx(raider.def.hook.sound, false, { x: raider.x, dir: raider.facing });
}

export function flyUp(game, hook, stepToward) {
  const { block, owner } = hook;
  if (!stepToward(hook, block, SPEED)) {
    return;
  }

  hook.state = 'tug';
  owner.moveTime = owner.move.tug.pullAt;
  addDust(game, { x: block.x, y: block.y, count: 4, color: FX_COLORS.brickDust });
  game.io.sfx('creak', false, { x: block.x });
}

// freed, the brick warns and falls as any loose block does
export function tugLoose(game, hook) {
  const { block, owner } = hook;
  if (owner.moveTime < owner.move.tug.freeAt) {
    return;
  }

  hook.state = 'back';
  if (block.state === 'hanging') {
    Object.assign(block, { state: 'warning', time: 0 });
    shake(game, 2, 8);
  }
}
