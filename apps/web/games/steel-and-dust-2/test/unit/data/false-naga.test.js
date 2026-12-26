import { describe, expect, it } from 'vitest';
import { BOSS_KITS } from '../../../src/data/enemies/boss-kits/index.js';
import { ENEMY_MOVES } from '../../../src/data/enemies/enemy-moves.js';
import { ENEMY_SPRITES } from '../../../src/data/enemies/enemy-sprites.js';
import { ENEMY_TYPES } from '../../../src/data/enemies/enemy-types.js';
import { moveLength } from '../../../src/data/moves/define-move.js';

const kit = BOSS_KITS.falseNaga;
const type = ENEMY_TYPES.falseNaga;
const HERO_TALL = 30;
const ITS_MOVES = [
  'falseNagaBite',
  'falseNagaPeck',
  'bladeTail',
  'overheats',
  'hotShots',
  'droneCall',
  'droneCalls',
  'burntOut',
  'deepGlide',
  'leapCall',
  'leapCalls',
  'leapOut',
  'leapBack',
  'poolLeap',
  'leapRise',
  'slabsGo',
  'overload',
];

const LONGEST_HELD = 32;

describe('the False Naga', () => {
  it("can be struck well over a hero's head, and is drawn in whole pixels", () => {
    const tall = type.hurtShape[1] * type.scale;

    expect(tall / HERO_TALL).toBeGreaterThan(1.2);
    expect([1, 2]).toContain((2 * ENEMY_SPRITES[type.sprite].density) / type.scale);
  });

  it('draws each of its moves from its own sheet, one drawing after another', () => {
    const { strips } = ENEMY_SPRITES[type.sprite];
    for (const id of ITS_MOVES) {
      const move = ENEMY_MOVES[id];
      for (const [at, strip, frame] of move.shows) {
        expect(frame, `${id} at ${at}`).toBeLessThan(strips[strip].frames);
      }

      const ticks = move.shows.map(([at]) => at);
      expect(ticks[0], id).toBe(0);
      expect(ticks, id).toEqual([...ticks].sort((one, other) => one - other));
      expect(ticks.at(-1), id).toBeLessThan(moveLength(move));
    }
  });

  it('holds no drawing for half a second in a move it is seen in', () => {
    for (const id of ITS_MOVES) {
      const move = ENEMY_MOVES[id];
      const { vanish: [gone, back] = [0, 0] } = move;
      const isGone = (at) => at >= gone && at < back;
      const marks = [...move.shows.map(([at]) => at), gone].sort((one, other) => one - other);
      const held = marks.slice(1).map((at, i) => (isGone(marks[i]) ? 0 : at - marks[i]));

      expect(Math.max(...held), id).toBeLessThanOrEqual(LONGEST_HELD);
    }
  });

  it('shows every blow at least half a second before it lands', () => {
    const { bolts, drones } = { ...ENEMY_MOVES.hotShots, ...ENEMY_MOVES.droneCall };

    expect(ENEMY_MOVES.falseNagaBite.startup).toBeGreaterThanOrEqual(30);
    expect(ENEMY_MOVES.bladeTail.startup).toBeGreaterThanOrEqual(30);
    expect(bolts.at - bolts.marksAt).toBeGreaterThanOrEqual(30);
    expect(drones.at).toBeLessThan(ENEMY_MOVES.droneCall.startup);
    expect(ENEMY_MOVES[kit.ultimate.move].startup).toBeGreaterThanOrEqual(90);
  });

  it('is never out of reach for five seconds', () => {
    const { leapCall, poolLeap, leapBack, leapRise, deepGlide, slabsGo, overload } = ENEMY_MOVES;
    const leaping = moveLength(leapCall) - leapCall.vanish[0] + moveLength(poolLeap);

    expect(leaping + leapRise.vanish[1]).toBeLessThan(300);
    expect(moveLength(leapBack)).toBeLessThan(60);
    for (const { vanish } of [deepGlide, slabsGo, overload]) {
      expect(vanish[1] - vanish[0]).toBeLessThan(120);
    }
  });

  it('turns at six tenths of its health: the slabs go, drones come from both ends, it leaps there and back', () => {
    const { phaseTwo, beats } = kit;
    const [tail, calls, leaps] = beats.turned.map((id) => ENEMY_MOVES[id]);

    expect(phaseTwo.below).toBe(kit.marks.due[0]);
    expect(ENEMY_MOVES[phaseTwo.opener].takesSlabs).toBeGreaterThan(0);
    expect(tail.slaps).toBeGreaterThan(0);
    expect(calls.drones.ends).toBe('both');
    expect(ENEMY_MOVES[ENEMY_MOVES[leaps.then].then].then).toBe('poolLeap');
  });

  it('stands open between the rounds of its overload, out of the way of the next', () => {
    const { opens, columns } = ENEMY_MOVES.overload;

    expect(opens).toHaveLength(columns.beats.length - 1);
    opens.forEach(([from, until], i) => {
      expect(from).toBeGreaterThan(columns.beats[i] + 20);
      expect(until).toBeLessThan(columns.beats[i + 1]);
    });
  });
});
