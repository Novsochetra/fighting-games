import { KRUT_KIT } from '../../src/data/enemies/boss-kits/krut.js';
import { selectMission } from '../../src/sim/stage/flow.js';
import { spawnEnemy } from '../../src/sim/stage/spawn-enemy.js';
import { groundAt } from '../../src/sim/stage/terrain.js';
import { COURT_LEFT } from './krut-court.js';
import { createPlayingGame, runTicks } from './test-game.js';

const VIEW = 384;

export function standOn(game, { mission, zone = 0, left }) {
  selectMission(game, mission);
  Object.assign(game, { arena: { left, right: left + VIEW }, gateRun: null, mode: 'play' });
  Object.assign(game.stage, { zoneIndex: zone, waveIndex: 0, spawnQueue: [] });
  game.camera.x = left;
}

// he has shown what he opens a fight with (kit-turns.js), so he turns at half health
export const hasOpened = (krut) => {
  krut.ai.kit.shownAt = Object.fromEntries(KRUT_KIT.opensWith.map((id) => [id, 0]));
};

// Krut met and past his greeting, `at` from the screen's left edge, with nothing else to think about: in
// the court of his own that krut-court.js opened, on the first road, which knows no place of his, or on
// the screen that starts at `left` in a `zone` of any `mission`
export function krutArena({ court = null, hero = 120, at = 260, io, settings, ...place } = {}) {
  const game = createPlayingGame({ io, settings });
  const { mission = court ?? 0, zone, left = court === null ? 0 : COURT_LEFT } = place;
  standOn(game, { mission, zone, left });
  game.player.x = left + hero;
  game.player.y = groundAt(game.terrain, game.player.x);
  spawnEnemy(game, 'krut', 1);

  const krut = game.boss;
  Object.assign(krut, { entering: false, x: left + at, facing: -1 });
  krut.ai.cooldown = 9999;
  krut.ai.kit = { readyAt: {}, ultReadyAt: 0, chain: null, greeted: true };

  return { game, krut, left };
}

// plays on tick by tick while `goesOn`, `most` ticks at the longest; `watch` sees each
export function playWhile({ game, krut }, goesOn, { most = 900, watch = () => {} } = {}) {
  let ticks = 0;
  while (ticks < most && goesOn()) {
    runTicks(game, 1);
    krut.ai.cooldown = 9999;
    watch(ticks);
    ticks++;
  }

  return ticks;
}
