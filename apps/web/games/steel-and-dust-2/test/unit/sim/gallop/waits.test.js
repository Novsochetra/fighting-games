import { describe, expect, it } from 'vitest';
import { ENEMY_TYPES } from '../../../../src/data/enemies/enemy-types.js';
import { ENEMY_SPRITES } from '../../../../src/data/enemies/enemy-sprites.js';
import { HOLDS, WAITS } from '../../../../src/data/gallop-boarding.js';
import { enemyAnimation } from '../../../../src/sim/enemy-animation.js';
import { updateWaits, waitingPose } from '../../../../src/sim/gallop/waits.js';
import { createGallopGame } from '../../../support/gallop-game.js';

const { sling } = WAITS;
const THROWS = [0, 1, 2, 3];

function slingerOnThatch(along) {
  const game = createGallopGame();
  const [raft] = game.boats;
  const [roof] = raft.roofs;
  const raider = {
    ...{ kind: 'sling', side: 'enemy', state: 'idle', x: roof.x + along, y: roof.y },
    ...{ airborne: false, animTime: 0, spriteStart: 0, def: ENEMY_TYPES.sling },
  };
  game.fighters.push(raider);

  return { game, raft, roof, raider };
}

describe('the slinger while he waits', () => {
  it('goes through poses his own sheet has, never the arm raised to throw', () => {
    const { strips } = ENEMY_SPRITES[ENEMY_TYPES.sling.sprite];
    for (const { pose } of sling) {
      const [strip, frame] = pose;

      expect(strips[strip].frames).toBeGreaterThan(frame);
      expect(strip === 'attack' && THROWS.includes(frame)).toBe(false);
    }
  });

  it('is never held in one for longer than half a second, all round the loop', () => {
    const whole = sling.reduce((sum, { ticks }) => sum + ticks, 0);
    const shown = Array.from({ length: whole }, (_, time) => String(waitingPose('sling', time)));

    sling.forEach(({ ticks }) => expect(ticks).toBeLessThanOrEqual(24));
    expect(new Set(shown).size).toBeGreaterThanOrEqual(3);
    expect(waitingPose('sling', whole)).toEqual(sling[0].pose);
    expect(waitingPose('poler', 0)).toBeNull();
  });

  it('is drawn so on the raft, and no longer once he moves', () => {
    const { game, raft, raider } = slingerOnThatch(20);
    updateWaits(game, raft);
    expect(enemyAnimation(raider, ENEMY_SPRITES[raider.def.sprite])).toEqual(
      waitingPose('sling', game.tickCount),
    );

    raider.state = 'walk';
    updateWaits(game, raft);
    expect(raider.waits).toBeNull();
  });

  it.each([1, 43])('steps in from the end of the pole, both feet on it (from %i)', (along) => {
    const { game, raft, roof, raider } = slingerOnThatch(along);
    for (let i = 0; i < 30; i++) {
      updateWaits(game, raft);
    }

    expect(raider.x).toBeGreaterThanOrEqual(roof.x + HOLDS.feet - 0.01);
    expect(raider.x).toBeLessThanOrEqual(roof.x + roof.width - HOLDS.feet + 0.01);
  });
});
