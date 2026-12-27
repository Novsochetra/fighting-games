import { describe, expect, it, vi } from 'vitest';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { hintAtShot } from '../../../src/sim/hazards/shot-hint.js';
import { showHint } from '../../../src/sim/hints.js';

const gameWith = (hint = null) => ({ hint, hintsSeen: {}, io: { saveHints: vi.fn() } });

describe('first-time tips', () => {
  it('show a tip once and remember it', () => {
    const game = gameWith();
    showHint(game, 'crate');
    expect(game.hint).toMatchObject({ id: 'crate', time: 0 });
    expect(game.io.saveHints).toHaveBeenCalledWith({ crate: 1 });
    game.hint = null;
    showHint(game, 'crate');
    expect(game.hint).toBeNull();
  });

  it('let the current tip finish first', () => {
    const game = gameWith({ id: 'move', time: 20 });
    showHint(game, 'dash');
    expect(game.hint.id).toBe('move');
    game.hint.time = 200;
    showHint(game, 'dash');
    expect(game.hint.id).toBe('dash');
  });
});

describe('the tip at a shot', () => {
  const onRoad = (missionIndex) => ({ ...gameWith(), missionIndex });
  const roadWhere = (test) => MISSIONS.findIndex(test);

  it('calls a bolt a bolt and a knife a knife, and is given once', () => {
    const named = roadWhere(({ namesBolts }) => namesBolts);
    const [sentries, slingers] = [onRoad(named), onRoad(named)];
    hintAtShot(sentries, { kind: 'bolt' });
    hintAtShot(slingers, { kind: 'knife' });
    expect([sentries.hint.keys, slingers.hint.keys]).toEqual([
      expect.stringContaining('bolts'),
      expect.stringContaining('knives'),
    ]);

    sentries.hint = null;
    hintAtShot(sentries, { kind: 'knife' });
    expect(sentries.hint).toBeNull();
  });

  it('is of knives at either on the roads before', () => {
    const game = onRoad(roadWhere(({ namesBolts }) => !namesBolts));
    hintAtShot(game, { kind: 'bolt' });
    expect(game.hint.id).toBe('sling');
  });
});
