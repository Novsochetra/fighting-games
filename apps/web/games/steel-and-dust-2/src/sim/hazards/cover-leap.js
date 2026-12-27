import { PAINTED_THEMES } from '../../art/painted-themes/index.js';
import { HIDE } from '../../data/ambush.js';
import { GRAVITY } from '../fighters/physics.js';
import { burstLeaves } from '../fx/canopy-fx.js';
import { burstGrit } from '../fx/grit-fx.js';
import { soilOf } from '../fx/soil.js';
import { heroNear } from '../coop/heroes.js';
import { missionOf } from '../stage/mission.js';
import { spawnRaiderAt } from '../stage/spawn-enemy.js';
import { strikeAsHeLands } from './leap-down.js';

const roadOf = (game) => PAINTED_THEMES[missionOf(game).theme];

function burst(game, cover, tell) {
  const { ambient, debris } = roadOf(game);
  const top = cover.y - cover.height;
  const leaves = tell?.burst !== 'grit' && (ambient.leaves ?? debris);

  if (leaves) {
    const band = { top: top - 4, bottom: top + 8, spread: cover.halfWidth * 0.6 };

    burstLeaves(game, { x: cover.x, colors: leaves, band });
    game.io.sfx('branchSnap', false, { x: cover.x });
    return;
  }

  const y = cover.y - (cover.crest ?? cover.height);
  burstGrit(game, { x: cover.x, y, colors: debris, dust: soilOf(game) });
  game.io.sfx('perchLeap', false, { x: cover.x });
}

// he springs up from his feet behind the cover, so he is seen rising over its top for a few frames,
// as fast as it takes to clear it by as much as a leap from its top would
const riseOver = (vy, height) => -Math.sqrt(vy * vy + 2 * GRAVITY * height);

// whose own weapon shows over the cover (`peeks`) crouches under it, not in the cover's middle, which may be
// the gap between two jars
const crouchedAt = (cover, tell) => cover.x + (tell?.peeks ? (cover.tuft?.[0] ?? 0) : 0);

// he vaults over the cover's top toward the nearest hero, weapon up, or, struck out of hiding,
// tumbles out over it to lie dazed at the hero's feet
export function leapOut(game, cover, { dazed }) {
  const { kind, tell } = cover.hider;
  const x = crouchedAt(cover, tell);
  const side = heroNear(game, x).x >= x ? 1 : -1;
  const raider = spawnRaiderAt(game, kind, { x, y: cover.y - (cover.rise ?? 0) });
  const [vx, vy] = dazed ? [HIDE.dazedVx, HIDE.dazedVy] : [HIDE.leapVx, HIDE.leapVy];

  Object.assign(raider, {
    airborne: true,
    state: dazed ? 'juggle' : 'air',
    vx: side * vx,
    vy: riseOver(vy, cover.height),
    dropping: !dazed,
  });

  // a tell that fled as he gathered himself has gone already
  const fled = cover.hider.fled ? cover.flushed : null;
  Object.assign(cover, {
    hider: null,
    leaper: dazed ? null : raider,
    flushed: fled ?? { tell, tick: game.tickCount },
    leapt: { tell, tick: game.tickCount, side },
  });

  burst(game, cover, tell);
  if (dazed) {
    game.io.sfx('blunt', false, { x: cover.x });
  }
}

export function landFromCover(game, cover) {
  if (strikeAsHeLands(game, cover.leaper)) {
    cover.leaper = null;
  }
}
