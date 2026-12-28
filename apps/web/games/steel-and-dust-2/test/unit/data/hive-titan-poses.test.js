import { describe, expect, it } from 'vitest';
import { ENEMY_SPRITES } from '../../../src/data/enemies/enemy-sprites.js';
import { HAND_POSES, LOOKS } from '../../../src/data/enemies/hive-titan-poses.js';
import { HIVE_TITAN_JETS } from '../../../src/data/enemies/hive-titan-sheet.js';
import { playPose, show, wayBetween } from '../../../src/sim/bosses/hive-titan/poses.js';

const { strips } = ENEMY_SPRITES.hiveTitan;
const framesOf = ({ strip, loop, way = [] }) => [...way, ...loop.map((index) => [strip, index])];
const tables = [
  ['looks', LOOKS],
  ['hands', HAND_POSES],
];

function shownBetween(part, pose, ticks) {
  show(part, pose);

  return Array.from({ length: ticks }, () => {
    playPose(part);

    return part.frame.join(' ');
  });
}

describe('the looks and claws of the Hive Titan', () => {
  it('are all drawn on his sheet', () => {
    for (const [, table] of tables) {
      for (const [name, pose] of Object.entries(table)) {
        for (const [strip, index] of framesOf(pose)) {
          expect(strips[strip]?.frames, `${name}: ${strip} ${index}`).toBeGreaterThan(index);
        }
      }
    }
  });

  it('are each reached from another, down to one they all come from', () => {
    for (const [name, table] of tables) {
      const roots = Object.keys(table).filter((pose) => !table[pose].by);
      expect(roots, name).toHaveLength(1);
      for (const from of Object.keys(table)) {
        for (const to of Object.keys(table)) {
          expect(wayBetween(table, from, to), `${from} to ${to}`).toBeInstanceOf(Array);
        }
      }
    }
  });

  it('go through the frames between, and back the same way', () => {
    const on = wayBetween(LOOKS, 'calm', 'open');
    expect(on).toEqual([...LOOKS.wrath.way, ...LOOKS.open.way]);
    expect(wayBetween(LOOKS, 'open', 'calm')).toEqual([...on].reverse());
    expect(wayBetween(LOOKS, 'calm', 'calm')).toEqual([]);
  });

  it('show each frame between before the new look begins', () => {
    const face = { pose: 'calm', way: [], posed: 0, frame: null };
    const seen = shownBetween(face, 'wrath', 12);
    expect([...new Set(seen)]).toEqual(['idle 1', 'idle 2', 'walk 0']);
  });

  it('have the place of the thruster in every frame of a claw', () => {
    const claws = new Set(Object.values(HAND_POSES).map(({ strip }) => strip));
    expect(Object.keys(HIVE_TITAN_JETS).sort()).toEqual([...claws].sort());
    for (const [strip, jets] of Object.entries(HIVE_TITAN_JETS)) {
      expect(jets, strip).toHaveLength(strips[strip].frames);
    }
  });
});
