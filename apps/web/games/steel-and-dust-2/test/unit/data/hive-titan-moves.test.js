import { describe, expect, it } from 'vitest';
import { HIVE_TITAN_KIT } from '../../../src/data/enemies/boss-kits/hive-titan.js';
import { ENEMY_MOVES } from '../../../src/data/enemies/enemy-moves.js';
import { HIVE_TITAN_MOVES } from '../../../src/data/enemies/moves/hive-titan-moves.js';
import {
  BREATH,
  CLAP,
  PALM,
  RINGS,
  STONES,
  SWEEP,
  ringsOver,
  stonesOver,
} from '../../../src/data/enemies/hive-titan-beats.js';
import { layoutFaceHome } from '../../../src/data/missions/face-home.js';
import { moveLength } from '../../../src/data/moves/define-move.js';

// the shortest sign a blow of his may give before it can hurt, in ticks
const SEEN_FOR = 40;
const moves = Object.entries(HIVE_TITAN_MOVES);

describe("Hive Titan's moves", () => {
  it('last until the last of their acts is over', () => {
    for (const [name, move] of moves) {
      const ends = move.acts.map(({ at = 0, over }) => at + over);
      expect(moveLength(move), name).toBe(Math.max(...ends) + 1);
    }
  });

  it('strike nothing themselves and never flinch', () => {
    for (const [name, move] of moves) {
      expect([move.damage, move.hitbox, move.armor], name).toEqual([0, null, true]);
    }
  });

  it('show their sign well before anything can hurt', () => {
    const { every } = RINGS;
    expect(PALM.land).toBeGreaterThanOrEqual(SEEN_FOR);
    expect(PALM.land - PALM.lock).toBeGreaterThanOrEqual(14);
    expect(SWEEP.rush).toBeGreaterThanOrEqual(SEEN_FOR);
    expect(CLAP.rush).toBeGreaterThanOrEqual(SEEN_FOR);
    expect(BREATH.pull).toBeGreaterThanOrEqual(SEEN_FOR);
    expect(STONES.spit).toBeGreaterThanOrEqual(SEEN_FOR);
    expect(RINGS.first + RINGS.wait).toBeGreaterThanOrEqual(60);
    expect(every).toBeGreaterThanOrEqual(90);
  });

  it('leave room for every stone spat and every ring closed', () => {
    expect(stonesOver(5)).toBeGreaterThan(STONES.spit + STONES.every * 4);
    expect(ringsOver(3)).toBeGreaterThan(RINGS.first + RINGS.every * 2 + RINGS.closed - 1);
  });

  it('go over into moves that exist, and lie open only after a blow', () => {
    for (const [name, { then, exposed }] of moves) {
      if (then) {
        expect(ENEMY_MOVES[then]?.exposed, name).toBe(true);
        expect(exposed, name).toBeUndefined();
      }
    }
  });

  it('are all in his kit, two joined in one after half his strength', () => {
    const { swaps, opener } = HIVE_TITAN_KIT.phaseTwo;
    for (const [plain, joined] of Object.entries(swaps)) {
      expect(HIVE_TITAN_MOVES[plain].acts).toHaveLength(1);
      expect(HIVE_TITAN_MOVES[joined].acts).toHaveLength(2);
    }

    expect(HIVE_TITAN_MOVES[opener]).toBeDefined();
    expect(HIVE_TITAN_MOVES[HIVE_TITAN_KIT.greeting]).toBeDefined();
    expect(HIVE_TITAN_MOVES[HIVE_TITAN_KIT.ultimate.move].bossUltimate).toBe(true);
  });
});

describe('the place of a boss who is a head and two claws', () => {
  it('is laid out from its zone, and only where a zone has one', () => {
    const faceHome = { at: 196, gongs: [44, 252] };
    expect(layoutFaceHome({ faceHome }, 1000)).toEqual({
      faceHome: { x: 1196, gongs: [1044, 1252] },
    });
    expect(layoutFaceHome({}, 1000)).toEqual({});
  });
});
