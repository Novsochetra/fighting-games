import { VIEW_WIDTH } from '../../config.js';
import { cameraTarget } from './camera.js';
import { currentZone } from './mission.js';

// a wave may come in from one edge only (`from`), where the other is closed to it, or each of its
// raiders from an edge of his own (a list)
const SIDES = { left: -1, right: 1 };
const sideOf = ({ from }, i) => SIDES[[from].flat()[i] ?? from] ?? (i % 2 ? 1 : -1);

// a lock wave pins the camera to the screen the hero is on until the wave is beaten; on a lake the
// boats carry the fight on down the zone, so the screen goes with them
function lockScreen(game) {
  if (game.arena.right - game.arena.left <= VIEW_WIDTH || currentZone(game).lake) {
    return;
  }

  const left = Math.round(cameraTarget(game));
  game.arena = { left, right: left + VIEW_WIDTH };
}

// a boss waiting on his own ground is there the moment his zone is entered, or a while after if he
// sleeps there. A wave may keep its raiders further apart (`gaps`, the ticks each comes in after the
// one before him)
const delayOf = (wave, i) => {
  if (wave.waitsAt !== undefined) {
    return wave.wakes ?? 1;
  }

  return wave.gaps?.[i] ?? (i === 0 ? 20 : 28);
};

export function releaseWave(game, wave) {
  wave.kinds.forEach((kind, i) => {
    game.stage.spawnQueue.push({
      kind,
      side: sideOf(wave, i),
      delay: delayOf(wave, i),
      ambush: wave.ambush,
      cover: wave.cover,
      tell: wave.tell,
      ...(wave.waitsAt !== undefined && { waitsAt: wave.waitsAt }),
      ...(wave.spots && { spots: wave.spots }),
      ...(wave.boat && { boat: wave.boat }),
      ...(wave.braces && { braces: wave.braces }),
      slot: i,
    });
  });

  if (wave.lock) {
    lockScreen(game);
  }
}
