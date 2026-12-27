import { startMove } from '../../fighters/actions.js';
import { holdsForTwin, standsReady } from '../../bosses/pair-director.js';
import { stormOver } from '../../bosses/storm-front.js';
import { isMissionBoss } from '../../stage/mission.js';
import { BOSS_MOVEMENT } from './boss-movement.js';
import { bossTurned, healthShare, phaseOf } from './kit-phase.js';
import { payTurn, trySkill } from './kit-skills.js';
import { noteMove, noteShown, oweSkill, owesOpening } from './kit-turns.js';
import { standStill } from './movement.js';
import { heroNear } from '../../coop/heroes.js';

export { bossTurned };

function kitState(boss) {
  boss.ai.kit ??= { readyAt: {}, ultReadyAt: 0, chain: null };

  return boss.ai.kit;
}

// a boss whose phase two opens with a move of its own (crumbling and reforming) plays it once, as
// soon as it is free after falling below the line
function tryOpener(game, boss, { kit, state }) {
  const { opener } = phaseOf(boss, kit);
  if (!opener || state.opened) {
    return false;
  }

  state.opened = true;
  noteMove(game, boss, opener);

  return startMove(game, boss, opener);
}

function tryGreeting(game, boss, { kit, state }) {
  if (!kit.greeting || state.greeted) {
    return false;
  }

  state.greeted = true;

  return startMove(game, boss, kit.greeting);
}

// a mid-boss met on a later road fights with its skills but keeps its ultimate for its own road
function tryUltimate(game, boss, { kit, state }) {
  const ultimate = kit.ultimate;
  const ready =
    ultimate &&
    isMissionBoss(game, boss) &&
    healthShare(boss) <= ultimate.below &&
    !owesOpening(boss, kit) &&
    game.tickCount >= state.ultReadyAt;
  if (ready && startMove(game, boss, ultimate.move)) {
    state.ultReadyAt = game.tickCount + ultimate.every;
    noteShown(game, boss, ultimate.move);

    return true;
  }

  return false;
}

function continueChain(game, boss, state) {
  const chain = state.chain;
  chain.left--;
  if (chain.left <= 0) {
    state.chain = null;
  }

  startMove(game, boss, chain.move);
}

function strikeClose(game, boss, { kit, distance, phase }) {
  if (distance >= kit.close.range) {
    return false;
  }

  const { moves } = kit.close;
  const picked = moves[(Math.random() * moves.length) | 0];
  const id = phase.swaps?.[picked] ?? picked;
  startMove(game, boss, id);
  noteMove(game, boss, id);
  oweSkill(boss);

  return true;
}

function attackOrMove(game, boss, context) {
  const { kit, distance, phase } = context;
  if (tryUltimate(game, boss, context) || payTurn(game, boss, context)) {
    return;
  }

  const inDust = Boolean(kit.keepsClear && stormOver(game, boss.x));
  if (!inDust && (trySkill(game, boss, context) || strikeClose(game, boss, context))) {
    return;
  }

  BOSS_MOVEMENT[kit.movement](boss, { game, distance, pace: phase.pace });
}

function waitForTwin(boss, movement) {
  if (standsReady(boss)) {
    standStill(boss);
  } else {
    BOSS_MOVEMENT.stalker(boss, movement);
  }
}

// a boss with a kit of its own picks from its skills by range and cooldown, and moves its own way
export function thinkKitBoss(game, boss, { kit, distance }) {
  const phase = phaseOf(boss, kit);
  if (holdsForTwin(game, boss)) {
    waitForTwin(boss, { distance, pace: phase.pace });
    return;
  }

  const state = kitState(boss);
  if (tryGreeting(game, boss, { kit, state }) || tryOpener(game, boss, { kit, state })) {
    return;
  }

  const player = heroNear(game, boss.x);
  if (state.chain && player.state !== 'down' && player.state !== 'getup') {
    continueChain(game, boss, state);
    return;
  }

  if (boss.ai.cooldown > 0) {
    BOSS_MOVEMENT[kit.movement](boss, { game, distance, pace: phase.pace });
    return;
  }

  if (player.state === 'down' || player.state === 'getup') {
    standStill(boss);
    return;
  }

  attackOrMove(game, boss, { kit, state, distance, phase });
}
