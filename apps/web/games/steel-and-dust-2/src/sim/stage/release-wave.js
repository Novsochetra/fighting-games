import { lockScreen } from './lock-screen.js';
import { delayOf, kindsOf } from './wave-raiders.js';

// a wave may come in from one edge only (`from`), where the other is closed to it, or each of its
// raiders from an edge of his own (a list)
const SIDES = { left: -1, right: 1 };
const sideOf = ({ from }, i) => SIDES[[from].flat()[i] ?? from] ?? (i % 2 ? 1 : -1);

export function releaseWave(game, wave) {
  kindsOf(game, wave).forEach((kind, i) => {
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
      ...(wave.earth && { earth: wave.earth }),
      ...(wave.braces && { braces: wave.braces }),
      slot: i,
    });
  });

  if (wave.lock) {
    lockScreen(game, wave);
  }
}
