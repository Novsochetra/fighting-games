import { WRATH_OF_THUNDER } from '../../data/ultimates/wrath-of-thunder.js';
import { runBlowList, startBlowRush } from './blow-rush.js';
import { moveAlong } from './rush-spot.js';
import { THUNDER_BLOWS } from './thunder-timing.js';
import { leaveUltShadow } from './ult-shadows.js';

const { dashAt, dashTicks, blows, blow: BLOW } = WRATH_OF_THUNDER;

export function startDash(game, player) {
  startBlowRush(game, player, { reach: blows[0].reach, spark: 'thundermasterBlast' });
  game.io.sfx('heavyThundermasterRelease');
}

export function dash(_game, player, time) {
  moveAlong(player, player.blowRush, (time - dashAt + 1) / dashTicks);
  leaveUltShadow(player);
}

export function runBlows(game, player, time) {
  runBlowList(game, player, { list: THUNDER_BLOWS, time, move: BLOW });
}
