import { describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../../src/data/missions/index.js';
import { callBox } from '../../../../src/render/hud/boss-call.js';
import { comboBox } from '../../../../src/render/hud/combo.js';
import { layPlayWords } from '../../../../src/render/hud/play-words.js';
import { CUT_AT } from '../../../../src/sim/ultimates/storm-timing.js';

const missionIndex = MISSIONS.findIndex((mission) => mission.outlinedWords);

const raider = (x, more) => ({
  ...{ side: 'enemy', def: {}, state: 'idle', hpBarTime: 40, hp: 5, hpLag: 5, maxHp: 10 },
  ...{ x, y: 184, scale: 1, move: null },
  ...more,
});

function playing(more) {
  const player = { side: 'player', x: 40, y: 184, def: {} };

  return {
    ...{ missionIndex, mode: 'play', fighters: [], floaters: [], stage: { zoneIndex: -1 } },
    ...{ camera: { x: 0 }, combo: { count: 0 }, device: {}, goArrowTime: 0, tickCount: 0, player },
    ...more,
  };
}

const barsOf = (fighters, more) =>
  layPlayWords(playing({ fighters, ...more })).bars.map(({ box }) => box);

const overlap = (one, other) =>
  one.left < other.left + other.width &&
  other.left < one.left + one.width &&
  one.top < other.top + other.height &&
  other.top < one.top + one.height;

describe("raiders' health bars", () => {
  it('never join into one where raiders stand side by side', () => {
    const [one, other, last] = barsOf([raider(100), raider(112), raider(120)]);

    expect([overlap(one, other), overlap(one, last), overlap(other, last)]).toEqual([
      false,
      false,
      false,
    ]);
  });

  it('stay where they are with room between them', () => {
    const [own] = barsOf([raider(100)]);

    expect(barsOf([raider(100), raider(130)])[0]).toEqual(own);
  });

  it('make no room for a bar nobody sees', () => {
    const beaten = raider(100, { state: 'ko' });
    const unhurt = raider(104, { hpBarTime: 0 });

    expect(barsOf([beaten, unhurt, raider(108)])).toEqual(barsOf([raider(108)]));
  });

  it("stand whole at the picture's edge, and nowhere for one who is off it", () => {
    expect(barsOf([raider(380)])[0].left).toBe(384 - 4 - 22);
    expect(barsOf([raider(420)])).toEqual([]);
  });

  it("are gone while Red Storm's cuts make shapes of ink of the raiders", () => {
    const player = { side: 'player', x: 40, y: 184, def: {}, state: 'ult', stateTime: CUT_AT };
    const casting = { settings: { hero: 'redstorm' }, player };

    expect(barsOf([raider(100)], casting)).toEqual([]);
  });
});

describe('the numbers of a blow', () => {
  it("never land on a raider's bar", () => {
    const floaters = [{ text: '12', x: 100, y: 146, time: 0 }];
    const { bars, words } = layPlayWords(playing({ fighters: [raider(100)], floaters }));

    expect(overlap(bars[0].box, words[0].box)).toBe(false);
  });
});

describe('the "!" before a blow', () => {
  it('stands clear of the bar over the same head', () => {
    const joints = { head: { x: 100, y: 152 } };
    const threat = { state: 'attack', move: { startup: 20 }, moveTime: 0, joints };
    const { bars, warnings } = layPlayWords(playing({ fighters: [raider(100, threat)] }));

    expect(warnings).toHaveLength(1);
    expect(overlap(bars[0].box, warnings[0])).toBe(false);
  });
});

describe('the "!" before a blow of the hero', () => {
  it('is not written: nobody is warned of his own', () => {
    const joints = { head: { x: 40, y: 152 } };
    const hero = { side: 'player', def: {}, x: 40, y: 184, scale: 1, hpBarTime: 0 };
    const striking = { ...hero, state: 'attack', move: { startup: 20 }, moveTime: 0, joints };

    expect(layPlayWords(playing({ fighters: [striking] })).warnings).toEqual([]);
  });
});

describe("a boss's call", () => {
  const call = { text: 'Storm of Feathers', x: 60, y: 60, time: 10, lasts: 90, color: 'red' };

  it('stands 8 px clear of the combo beside it', () => {
    const game = playing({ floaters: [{ ...call }], combo: { count: 99, damage: 9999 } });
    const { left, width } = callBox(game);

    expect(comboBox(game).left - left - width).toBeGreaterThanOrEqual(8);
  });

  it('is gone the moment he yields', () => {
    const floaters = [{ ...call }];

    expect(callBox(playing({ floaters }))).not.toBeNull();
    expect(callBox(playing({ floaters, boss: { yielding: {}, def: {} } }))).toBeNull();
  });
});
