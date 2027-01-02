import { describe, expect, it } from 'vitest';
import { ENEMY_ATLAS } from '../../../src/data/enemies/atlas/index.js';
import { BOSS_KITS } from '../../../src/data/enemies/boss-kits/index.js';
import { PRISM_HUNTER_KIT as KIT } from '../../../src/data/enemies/boss-kits/prism-hunter.js';
import { ENEMY_MOVES } from '../../../src/data/enemies/enemy-moves.js';
import { ENEMY_SPRITES } from '../../../src/data/enemies/enemy-sprites.js';
import { ENEMY_TYPES } from '../../../src/data/enemies/enemy-types.js';
import { PRISM_HUNTER_MOVES } from '../../../src/data/enemies/moves/prism-hunter-moves.js';
import {
  CAGE,
  DARTS,
  HIGH_BEAM,
  KNEEL,
  LEAP,
  LONG_KNEEL,
  LOW_BEAM,
  SHOT,
  THRUST,
} from '../../../src/data/enemies/prism-hunter-beats.js';
import { HANGING, LEAP_AT } from '../../../src/data/enemies/prism-hunter-places.js';
import { FX_SPRITES } from '../../../src/data/fx-sprites.js';
import { moveLength } from '../../../src/data/moves/define-move.js';

const LEAST_SIGN = 30;
const HALF_OF_A_HERO = 6;
const HERO_RUNS = 2.5;
const SECOND = 60;
const { swaps, opener, pace } = KIT.phaseTwo;
const skills = KIT.skills.map(({ move }) => move);

// each sign of his in ticks of the game, as they are once he is roused and quicker
const SIGNS = {
  thrust: THRUST.lands,
  'low beam': LOW_BEAM.fires - LOW_BEAM.opens,
  'high beam': HIGH_BEAM.fires,
  'mirror shot': SHOT.fires - SHOT.opens - SHOT.flies,
  leap: LEAP.lands,
  'first star dart': DARTS.first - DARTS.hangs,
  'row of the cage': CAGE.warn,
};

describe('the moves of the Prism Hunter', () => {
  it.each(Object.entries(SIGNS))('show the sign of the %s half a second, roused too', (_, sign) => {
    expect(sign / pace).toBeGreaterThanOrEqual(LEAST_SIGN);
  });

  it('leave time to run off the mark of his leap once it stands still', () => {
    const runs = ((LEAP.lands - LEAP.lock) / pace) * HERO_RUNS;
    expect(runs).toBeGreaterThanOrEqual(LEAP_AT.half + HALF_OF_A_HERO);
  });

  it('leave a second between two rows of the cage, and a pause after each blow', () => {
    CAGE.rows.slice(1).forEach((row, i) => {
      expect((row - CAGE.rows[i]) / pace).toBeGreaterThanOrEqual(SECOND);
    });
    for (const { lands, over } of [THRUST, LEAP]) {
      expect(over - lands).toBeGreaterThanOrEqual(LEAST_SIGN);
    }
  });

  it('leave him open for a second and a half and more, and longer after the cage', () => {
    expect(KNEEL.wakes - KNEEL.sinks).toBeGreaterThanOrEqual(SECOND * 1.5);
    expect(LONG_KNEEL.wakes - LONG_KNEEL.sinks).toBeGreaterThan(KNEEL.wakes - KNEEL.sinks);
    expect(PRISM_HUNTER_MOVES[KIT.ultimate.move].then).toBe('hunterKneelsLong');
  });

  it('never strike by themselves, and none of them can be thrown out of its course', () => {
    for (const [name, move] of Object.entries(PRISM_HUNTER_MOVES)) {
      expect(move, name).toMatchObject({ damage: 0, hitbox: null, armor: true });
      const lasts = Math.max(...move.acts.map(({ at = 0, over }) => at + over));
      expect(moveLength(move), name).toBeGreaterThan(lasts);
    }
  });

  it('are all in his kit, each reached from another', () => {
    const { greeting, rises, waits, rest, ultimate } = KIT;
    const named = [greeting, rises, waits, rest, opener, ultimate.move, ...skills];
    const all = [...named, ...Object.values(swaps), 'hunterStruck', 'hunterKneelsLong'];
    expect(all.sort()).toEqual(Object.keys(PRISM_HUNTER_MOVES).sort());
    all.forEach((name) => expect(ENEMY_MOVES[name], name).toBe(PRISM_HUNTER_MOVES[name]));
  });
});

describe('the Prism Hunter', () => {
  it('has every pose on his sheet, in the packed one too, with a place in it for each mirror', () => {
    const { strips } = ENEMY_SPRITES[ENEMY_TYPES.prismHunter.sprite];
    for (const [strip, { frames }] of Object.entries(strips)) {
      expect(HANGING[strip], strip).toHaveLength(frames);
      HANGING[strip].forEach((places) => expect(places).toHaveLength(3));
    }

    expect(ENEMY_ATLAS.prismHunter).toBeTruthy();
  });

  it('fights alone, and has his kit under his own name', () => {
    expect(ENEMY_TYPES.prismHunter).toMatchObject({ name: 'Prism Hunter', fightsAlone: true });
    expect(BOSS_KITS.prismHunter).toBe(KIT);
  });

  it('has his mirrors, his darts, his light, his dust and his plates among the effects', () => {
    expect(FX_SPRITES).toMatchObject({
      hunterMirrors: { frames: 7 },
      hunterDart: { frames: 1 },
      hunterBeam: { frames: 5 },
      hunterDust: { frames: 6 },
      hunterPlates: { frames: 3 },
    });
  });
});
