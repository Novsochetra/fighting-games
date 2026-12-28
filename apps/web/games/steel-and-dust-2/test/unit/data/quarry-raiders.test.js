import { readFileSync } from 'node:fs';
import { describe, expect, it } from 'vitest';
import { ENEMY_MOVES } from '../../../src/data/enemies/enemy-moves.js';
import { ENEMY_SPRITES } from '../../../src/data/enemies/enemy-sprites.js';
import { QUARRY_RAIDERS } from '../../../src/data/enemies/types/quarry-raiders.js';
import { missionEnemySheets } from '../../../src/data/missions/mission-enemies.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { lowestRow, readSheet } from '../../support/sheet-cells.js';

const { sawyer, crater } = QUARRY_RAIDERS;
const SHEETS = new URL('../../../assets/sprites/enemies/', import.meta.url);
const WORN = [sawyer, crater, { ...crater, ...crater.bare }];
const OTHER_STRIPS = { crateReel: 'reel' };

const movesOf = ({ attackMove, secondMove, lungeMove, lunge }) =>
  [attackMove, secondMove, lunge ? lungeMove : null].filter(Boolean);

describe('the quarry raiders', () => {
  it('have every move they strike with, and a strip of their own for each that names one', () => {
    for (const def of WORN) {
      for (const id of movesOf(def)) {
        const { strip = 'attack' } = ENEMY_MOVES[id];
        expect(ENEMY_SPRITES[def.sprite].strips[strip], `${def.sprite} ${id}`).toBeDefined();
      }
    }

    expect(ENEMY_SPRITES.craterBare.strips[OTHER_STRIPS.crateReel]).toBeDefined();
  });

  it('load every sheet a raider may change into with the mission that has him', () => {
    const index = MISSIONS.findIndex((mission) => mission.theme === 'banteayChhmar');
    const sheets = [...missionEnemySheets(index)];

    expect(sheets).toEqual(expect.arrayContaining(['sawyer', 'crater', ...crater.otherSprites]));
    expect([...crater.crate, crater.bare.sprite]).toEqual(crater.otherSprites);
  });

  it('stand with their feet on the feet line', () => {
    for (const id of ['sawyer', 'crater', 'craterSplit', 'craterBare']) {
      const { sprite, image, cellOf } = readSheet(id);
      for (const strip of ['idle', 'walk']) {
        for (let frame = 0; frame < sprite.strips[strip].frames; frame++) {
          const low = lowestRow(image, cellOf(strip, frame));
          expect(low, `${id} ${strip} ${frame}`).toBe(sprite.feetY);
        }
      }
    }
  });

  it('wear a sheet of its own for each state of the crate', () => {
    const drawings = ['crater', ...crater.crate].map((id) =>
      readFileSync(new URL(ENEMY_SPRITES[id].file, SHEETS)),
    );

    expect(drawings[0].equals(drawings[1])).toBe(false);
    expect(drawings[1].equals(drawings[2])).toBe(false);
  });
});
