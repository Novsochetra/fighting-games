import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { KRUT_KIT } from '../../../src/data/enemies/boss-kits/krut.js';
import { ENEMY_SPRITES } from '../../../src/data/enemies/enemy-sprites.js';
import { startMove } from '../../../src/sim/fighters/actions.js';
import { enemyAnimation } from '../../../src/sim/enemy-animation.js';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import { closeCourt, openCourt } from '../../support/krut-court.js';
import { krutArena, playWhile } from '../../support/krut-arena.js';
import { seededRandom } from '../../support/seeded-random.js';

const originalRandom = Math.random;
const OFF_THE_FLOOR = 10;
// the frames drawn with his feet flat on something
const ON_HIS_FEET = new Set(['walk', 'ko', 'land', 'perch', 'bow', 'ascend', 'stone', 'rise 0']);

const shown = (krut) => {
  const [strip, frame] = enemyAnimation(krut, ENEMY_SPRITES.krut);

  return `${strip} ${frame}` === 'rise 0' ? 'rise 0' : strip;
};

const heightOf = ({ game, krut }) => groundAt(game.terrain, krut.x) - krut.y;

// the strips shown while he is in the air: on this road there is no stone for him to perch on either
function shownInTheAir(arena) {
  const seen = new Set();
  playWhile(arena, () => arena.krut.move || arena.krut.state === 'juggle', {
    watch: () => {
      if (heightOf(arena) > OFF_THE_FLOOR) {
        seen.add(shown(arena.krut));
      }
    },
  });

  return [...seen];
}

const { greeting, close, skills, ultimate, phaseTwo } = KRUT_KIT;
const STARTS = [
  greeting,
  ...close.moves,
  ...skills.map(({ move }) => move),
  phaseTwo.opener,
  ultimate.move,
];

const isOnHisFeet = (strip) => ON_HIS_FEET.has(strip);

// struck out of the air he knelt on nothing all the way down, and he gathered himself for the stoop on
// flat feet over the hero's head
describe('Krut in the air', () => {
  beforeEach(() => {
    Math.random = seededRandom(29);
  });
  afterEach(() => {
    Math.random = originalRandom;
    closeCourt();
  });

  it.each(STARTS)('is never drawn standing or kneeling there: %s', (id) => {
    const arena = krutArena();
    arena.game.player.invincible = 99999;
    startMove(arena.game, arena.krut, id);
    expect(shownInTheAir(arena).filter(isOnHisFeet)).toEqual([]);
  });

  it('folds his wings on a perch of his own', () => {
    const arena = krutArena({ court: openCourt() });
    startMove(arena.game, arena.krut, 'krutLowPerch');
    playWhile(arena, () => arena.krut.move?.id === 'krutLowPerch');
    expect(shown(arena.krut)).toBe('perch');
  });

  it('reels as he is struck down, and kneels once he is on the floor', () => {
    const arena = krutArena();
    Object.assign(arena.krut, { state: 'juggle', airborne: true, vy: -3, vx: 1 });
    playWhile(arena, () => arena.krut.state === 'juggle', {
      watch: () => arena.krut.airborne && expect(shown(arena.krut)).toBe('hurt'),
    });
    expect([arena.krut.move.id, shown(arena.krut)]).toEqual(['krutKneel', 'ko']);
    expect(shownInTheAir(arena).filter(isOnHisFeet)).toEqual([]);
  });
});
