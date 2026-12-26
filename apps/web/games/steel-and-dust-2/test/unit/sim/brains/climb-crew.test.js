import { describe, expect, it } from 'vitest';
import { RIVER_CREW } from '../../../../src/data/missions/specs/25-neak-pean-crew.js';
import { tryClimb } from '../../../../src/sim/brains/enemy/climb.js';
import { tryComeDown } from '../../../../src/sim/brains/enemy/come-down.js';
import { standing } from '../../../support/river-crew.js';

const { after, hemmed } = RIVER_CREW.comesDown;

// the first pillar of the causeway to stand on, and where the zone's own columns begin
function pillarOf() {
  const { game, at } = standing('causeway', 0);
  const pillar = game.terrain.platforms.find(({ x }) => x > at(0));

  return { top: pillar.y, middle: pillar.x + pillar.width / 2 - at(0) };
}

const PILLAR = pillarOf();
const ON_IT = PILLAR.middle;
const upOn = (fighter) => Object.assign(fighter, { y: PILLAR.top });

function under(...kinds) {
  const scene = standing('causeway', ON_IT);
  upOn(scene.game.player);
  const [climber, ...others] = kinds.map((kind, i) => scene.putAt(kind, ON_IT - (i ? 0 : 24)));
  others.forEach(upOn);

  return { game: scene.game, climber };
}

describe('a raider of the crew under a hero who stands on a pillar', () => {
  it('leaps up to him, past one of another kind', () => {
    const alone = under('diver');
    expect(tryClimb(alone.game, alone.climber)).toBe(true);

    const beside = under('diver', 'oarsman');
    expect(tryClimb(beside.game, beside.climber)).toBe(true);
  });

  it('waits below where one just like him stands up there', () => {
    const { game, climber } = under('diver', 'diver');

    expect(tryClimb(game, climber)).toBe(false);
    expect(climber.airborne).toBe(false);
  });
});

describe('a raider of the crew over a hero who stands below him', () => {
  function ticksUntilDown(barred) {
    const scene = standing('causeway', ON_IT + 30);
    const raider = upOn(scene.putAt('diver', ON_IT));
    for (let tick = 1; tick <= after; tick++) {
      raider.ai.barred = barred;
      if (tryComeDown(scene.game, raider)) {
        return tick;
      }
    }

    return null;
  }

  it('comes down after a while, and sooner when he has no room up there', () => {
    expect(ticksUntilDown(0)).toBe(after);
    expect(ticksUntilDown(1)).toBe(hemmed);
  });
});
