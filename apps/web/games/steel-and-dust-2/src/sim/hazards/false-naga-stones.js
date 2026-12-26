import { CHEST_TICKS } from '../bosses/false-naga-chest.js';
import { middleOf, pavingOf } from '../bosses/false-naga-places.js';
import { dropsUp, poolSplash, ringAt } from '../bosses/false-naga-water.js';
import { shake } from '../fx/camera-fx.js';
import { missionOf } from '../stage/mission.js';
import { SLAB, ownPlatforms, stoneShot } from './false-naga-decks.js';
import { bringSlab } from './false-naga-slab-back.js';
import { SLAB_DIPS, SLAB_DROPS, SLAB_TICKS, moveSlab } from './false-naga-slab.js';

// at the turn its drones carry off the slabs that stood over its waves, each to the water nearest, and
// it keeps in mind which they were
export function carrySlabsOff(game, boss) {
  const platforms = ownPlatforms(game);
  const slabs = platforms.filter(({ kind }) => kind === SLAB);
  boss.pool.slabs = slabs.map(({ art, kind }) => art ?? kind);
  boss.pool.sockets = slabs.map(({ x, width }) => x + width / 2);

  const { row } = pavingOf(game);
  slabs.forEach((slab, i) => {
    platforms.splice(platforms.indexOf(slab), 1);
    const x = boss.pool.sockets[i];
    const direction = Math.sign(x - middleOf(game));
    const from = { x, y: slab.y };
    game.projectiles.push(
      stoneShot(boss, { kind: 'falseNagaSocket', x, y: row, direction }),
      stoneShot(boss, { kind: 'falseNagaSlab', art: boss.pool.slabs[i], ...from, from, direction }),
    );
    ringAt(game, x + direction * 12);
  });

  shake(game, 2, 20);
}

// a road that is begun anew from the middle of its fight has its slabs where they stood
export function settleSlabs(game) {
  const isSlab = ({ kind }) => kind === SLAB;
  const slabs = missionOf(game).terrain.platforms.filter(isSlab);
  if (!slabs.length) {
    return;
  }

  const platforms = ownPlatforms(game);
  const others = platforms.filter((platform) => !isSlab(platform));
  platforms.splice(0, platforms.length, ...others, ...slabs);
}

export function carrySlab(game, slab) {
  if (slab.comes) {
    bringSlab(game, slab);

    return;
  }

  moveSlab(slab);
  if (slab.time === SLAB_DIPS) {
    ringAt(game, slab.x);
    dropsUp(game, { x: slab.x + slab.direction * 12, y: slab.y + 18 });
  }

  if (slab.time === SLAB_DROPS) {
    poolSplash(game, slab.x, { scale: 1.4 });
    shake(game, 3, 14);
  }
}

const NOWHERE = {
  area: ({ x, y }) => ({ x, y, width: 0, height: 0 }),
  hit: null,
  enemyWeapon: 'none',
};

export const STONE_RULES = {
  falseNagaSlab: { range: SLAB_TICKS, ...NOWHERE },
  falseNagaSocket: { range: Infinity, ...NOWHERE },
  falseNagaChest: { range: CHEST_TICKS, ...NOWHERE },
};
