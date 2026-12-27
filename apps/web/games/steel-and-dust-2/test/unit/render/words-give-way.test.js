import { describe, expect, it } from 'vitest';
import { clearOfWords, tagShare } from '../../../src/render/fighters/player-tags.js';
import { shownInDoorway } from '../../../src/render/fighters/doorway.js';
import { freeRow, letterShare } from '../../../src/render/hud/banner-place.js';
import { evenLines } from '../../../src/render/hud/even-lines.js';
import { HUD_BOTTOM } from '../../../src/render/hud/top-bar.js';
import { GROUND_Y, VIEW_HEIGHT } from '../../../src/config.js';
import { ENEMY_TYPES } from '../../../src/data/enemies/enemy-types.js';
import { HINTS } from '../../../src/data/hints.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { hintShown } from '../../../src/render/overlays/hint-place.js';
import { heroBoxes, isOver } from '../../../src/ui/screen/pad-gives-way.js';

describe("a zone's name", () => {
  const words = { half: 90, height: 15 };

  it('takes the first row no hero stands in', () => {
    const inFirst = [{ x: 192, y: 90 }];

    expect(freeRow([64, 100], { ...words, heroes: [] })).toBe(64);
    expect(freeRow([64, 100], { ...words, heroes: inFirst })).toBe(100);
  });

  it('looks for him where the name stands', () => {
    const middle = 92;
    const inMiddle = [{ x: middle, y: 90 }];

    expect(freeRow([64, 100], { ...words, middle, heroes: inMiddle })).toBe(100);
    expect(freeRow([64, 100], { half: 60, height: 15, heroes: inMiddle })).toBe(64);
  });

  it('gives way letter by letter to a hero who jumps into it', () => {
    const hero = [{ x: 150, y: 90 }];
    const letter = { row: 64, height: 15 };

    expect(letterShare({ ...letter, x: 150 }, hero)).toBe(0);
    expect(letterShare({ ...letter, x: 200 }, hero)).toBe(1);
  });
});

describe("a boss's call", () => {
  it('stands on two lines as even as its words allow', () => {
    expect(evenLines('Storm of Feathers')).toEqual(['Storm of', 'Feathers']);
    expect(evenLines('Gale')).toEqual(['Gale']);
  });
});

describe('a hint', () => {
  const krutBoss = { def: ENEMY_TYPES.krut, scale: ENEMY_TYPES.krut.scale };
  const missionIndex = MISSIONS.findIndex((mission) => mission.outlinedWords);
  const device = { touchUsed: false };
  const game = { missionIndex, hint: { id: 'ult', ...HINTS.ult }, device };
  const feather = { id: 'feather', ...HINTS.feather };
  const fight = {
    ...game,
    ...{ camera: { x: 0 }, floaters: [], boss: { state: 'idle', def: {}, x: 260 } },
  };

  it("lies under everyone's feet on a road that fills its sky, and whole on the screen", () => {
    const { box } = hintShown(game);

    expect(box.top).toBeGreaterThan(GROUND_Y + 8);
    expect(box.top + box.height).toBeLessThanOrEqual(VIEW_HEIGHT - 4);
  });

  it('hangs in the free sky while a boss is fought, half as wide, off his floor and off him', () => {
    const inFight = (x) => ({ ...fight, hint: { ...feather }, boss: { ...fight.boss, x } });
    const [left, right] = [inFight(260), inFight(90)].map((each) => hintShown(each).box);
    const { width } = hintShown({ ...game, hint: feather }).box;

    expect(left.left + left.width).toBeLessThan(260 - 100);
    expect(right.left).toBeGreaterThan(90 + 100);
    for (const box of [left, right]) {
      expect(box.top).toBeGreaterThan(HUD_BOTTOM);
      expect(box.top + box.height).toBeLessThan(100);
      expect(box.width).toBeLessThan(width * 0.6);
    }
  });

  // Bug: Krut flew in under it, and it hid his head as it told the player to watch his eyes
  it('goes to the other side as a boss flies in under it, and stays there as he passes low', () => {
    const hint = { ...feather };
    const { def, scale } = krutBoss;
    const at = (x, y) => {
      const boss = { state: 'attack', def, scale, facing: -1, x, y };

      return hintShown({ ...fight, hint, boss }).box;
    };
    const first = at(260, 140);
    const moved = at(90, 140);

    expect(first.left + first.width).toBeLessThan(260 - 16);
    expect(moved.left).toBeGreaterThan(90 + 16);
    expect(at(270, GROUND_Y - 4)).toEqual(moved);
    expect(at(270, 140)).toEqual(first);
  });

  it('never jumps to and fro over a head it would hide at either side', () => {
    const hint = { id: 'heavyBar', ...HINTS.heavyBar };
    const { def, scale } = krutBoss;
    const seen = Array.from({ length: 384 }, (_, x) => {
      const boss = { state: 'idle', def, scale, facing: 1, x, y: 140 };

      return [1, 2, 3].map(() => hintShown({ ...fight, hint, boss }).box.left);
    });

    expect(seen.filter((lefts) => new Set(lefts).size > 1)).toEqual([]);
  });

  it('keeps its side while the boss crosses over, and waits for the plates of his call and his name', () => {
    const hint = { ...feather };
    const call = { text: 'Storm of Feathers', x: 60, y: 60, time: 10, lasts: 90, color: 'red' };
    const at = (x, floaters = []) => ({ ...fight, hint, floaters, boss: { ...fight.boss, x } });
    const first = hintShown(at(260)).box;

    expect(hintShown(at(60)).box).toEqual(first);
    expect(hintShown(at(60, [call]))).toBeNull();

    const banner = { text: 'Krut', sub: 'Final boss', side: 'left' };
    const named = { ...at(260), banner, boss: { ...fight.boss, def: { name: 'Krut' } } };
    expect(hintShown(named)).toBeNull();
  });

  it('leaves the screen to the words of his end', () => {
    expect(hintShown({ ...fight, boss: { ...fight.boss, yielding: {} } })).toBeNull();
  });

  it('stays under the panels on the roads played before', () => {
    expect(hintShown({ ...game, missionIndex: 0 }).y).toBe(HUD_BOTTOM + 8);
  });
});

describe("a player's tag", () => {
  it('stands over the words it would lie on, and stays where there are none', () => {
    const words = [{ left: 70, top: 120, width: 60, height: 10 }];

    expect(clearOfWords({ x: 100, y: 124 }, words)).toBeLessThan(116);
    expect(clearOfWords({ x: 160, y: 124 }, words)).toBe(124);
  });

  it('goes over the next one too, where two lie on each other', () => {
    const [low, high] = [
      { left: 70, top: 120, width: 60, height: 10 },
      { left: 80, top: 110, width: 30, height: 5 },
    ];

    expect(clearOfWords({ x: 100, y: 124 }, [high, low])).toBeLessThan(105);
  });

  it('fades where a raider or a boss stands close to its hero, and comes back when he is beaten', () => {
    const shareBeside = (more) => {
      const man = { side: 'enemy', state: 'idle', def: {}, x: 118, y: 184, ...more };

      return tagShare({ fighters: [man] }, { x: 100, y: 184 });
    };

    expect(shareBeside({ x: 180 })).toBe(1);
    expect(shareBeside({})).toBeLessThan(0.5);
    expect(shareBeside({ def: { halfWidth: 26 }, x: 130 })).toBe(0);
    expect(shareBeside({ state: 'ko' })).toBe(1);
    expect(shareBeside({ y: 100 })).toBe(1);
  });

  it('goes into the dark of a door with its hero', () => {
    const [player, partner] = [{}, {}];
    const inDoor = (gateRun) => ({ player, partner, gateRun });

    expect(shownInDoorway(inDoor(null), player)).toBe(1);
    expect(shownInDoorway(inDoor({ inDoorway: true, phase: 'enter', alpha: 0.4 }), player)).toBe(
      0.4,
    );
    expect(shownInDoorway(inDoor({ phase: 'gone' }), player)).toBe(0);
    expect(shownInDoorway(inDoor({ phase: 'gone' }), partner)).toBe(1);
  });
});

describe('a control of the touch pad', () => {
  it('is over a hero only where he stands on the page', () => {
    const stage = { left: 100, top: 0, width: 768, height: 432 };
    const heroes = heroBoxes([{ x: 1020, y: 184 }], { camera: { x: 1000 }, stage });

    expect(isOver({ left: 100, right: 180, top: 300, bottom: 400 }, heroes)).toBe(true);
    expect(isOver({ left: 300, right: 380, top: 300, bottom: 400 }, heroes)).toBe(false);
  });
});
