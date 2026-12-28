import { describe, expect, it } from 'vitest';
import { ENEMY_TYPES } from '../../../src/data/enemies/enemy-types.js';
import { ENEMY_MOVES } from '../../../src/data/enemies/enemy-moves.js';
import { KRUT_MOVES } from '../../../src/data/enemies/moves/krut-moves.js';
import { QUARRY_MOVES } from '../../../src/data/enemies/moves/quarry-moves.js';
import { HIVE_TITAN_MOVES } from '../../../src/data/enemies/moves/hive-titan-moves.js';
import { WALL_MOVES } from '../../../src/data/enemies/moves/wall-moves.js';
import { MOVE_ORDER } from '../../../src/data/move-list.js';
import { defineMove, normalizeMoves } from '../../../src/data/moves/define-move.js';
import { WEAPONS } from '../../../src/data/weapons/index.js';

describe('defineMove', () => {
  it('derives hitstop from damage', () => {
    const stop = (damage) => defineMove({ name: 'x', frames: [1, 1, 1], damage }).hitstop;
    expect([stop(4), stop(7), stop(10), stop(14)]).toEqual([5, 7, 9, 11]);
  });

  it('derives hitstun and keeps extra fields', () => {
    const move = defineMove({ name: 'Jab', frames: [4, 2, 9], damage: 4, forward: 0.6 });
    expect(move).toMatchObject({ startup: 4, active: 2, recovery: 9, hitstun: 16, forward: 0.6 });
  });

  it('names moves, marks aerial ones and opens the cancel window after the strike', () => {
    const moves = normalizeMoves({
      L1: defineMove({ name: 'a', frames: [4, 2, 9], damage: 4 }),
      AL: defineMove({ name: 'b', frames: [5, 3, 10], damage: 5 }),
    });
    expect(moves.L1).toMatchObject({ id: 'L1', aerial: false, cancelWindow: [6, 15] });
    expect(moves.AL.aerial).toBe(true);
  });
});

describe('move tables', () => {
  it('give every weapon every move in the move list', () => {
    for (const weapon of Object.values(WEAPONS)) {
      expect(Object.keys(weapon.moves).sort()).toEqual([...MOVE_ORDER].sort());
    }
  });

  it('only chain into moves that exist', () => {
    for (const weapon of Object.values(WEAPONS)) {
      for (const move of Object.values(weapon.moves)) {
        for (const next of Object.values(move.next)) {
          expect(weapon.moves[next], `${weapon.name} ${move.name} -> ${next}`).toBeDefined();
        }
      }
    }
  });

  it('give enemies their own moves', () => {
    expect(Object.keys(ENEMY_MOVES)).toEqual([
      'punch',
      'stab',
      'lunge',
      'swipe',
      'slam',
      'toss',
      'bash',
      'charge',
      'dropSlam',
      'pipe',
      'claw',
      'pounce',
      'crosscut',
      'spear',
      'haymaker',
      'sting',
      'lob',
      'bolt',
      'spit',
      'sandblast',
      'crescentDash',
      'warHorn',
      'tempest',
      'boulderLob',
      'spikeLine',
      'spikeCross',
      'landslide',
      'hornRush',
      'uppercut',
      'dazed',
      'dazedLong',
      'stampede',
      'stampedeBack',
      'stampedeLast',
      'venomSpit',
      'venomSpray',
      'coilLash',
      'hypnoticGaze',
      'burrow',
      'burrowTwice',
      'emerge',
      'tailSting',
      'hiveSwarm',
      'packCall',
      'packCallThree',
      'leapingMaul',
      'bloodFrenzy',
      'frenzy2',
      'frenzy3',
      'frenzy4',
      'frenzy5',
      'frenzyPant',
      'thunderFist',
      'dustDevil',
      'dustDevils',
      'eyeOfStorm',
      'fireFlail',
      'fireFlailHot',
      'slagPot',
      'meltdown',
      'overheated',
      'mirageClones',
      'mirageVolley',
      'mirageBlink',
      'scarabCarpet',
      'curseOfSun',
      'sunBroken',
      'chainHook',
      'chainHookTwice',
      'hookChop',
      'hookChopTwice',
      'hookChopAgain',
      'guardCounter',
      'guardStrike',
      'executionersRound',
      'roundBack',
      'roundCleave',
      'stoneGaze',
      'stoneGlare',
      'figRoots',
      'figThicket',
      'fourFaces',
      'crumble',
      'serpentSlash',
      'tailSlam',
      'tidalCoil',
      'tidalCoils',
      'sevenHeads',
      'rainbowNaga',
      'nagaSpent',
      'clawSwipe',
      'pawSlam',
      'tigerPounce',
      'tigerRoar',
      'ledgeLeap',
      'ledgeDive',
      'ledgeRise',
      'ledgeDive2',
      'ledgeRise2',
      'ledgeDive3',
      'kiteGale',
      'chop',
      'heave',
      'steal',
      'brickThrow',
      'figToss',
      'beamSwing',
      'ram',
      'hookRake',
      'ropeHook',
      'hookYank',
      'ropeTug',
      'crocDazed',
      'crocDazedLong',
      'jawsRush',
      'tailWhip',
      'deathRoll',
      'deathRollBack',
      'deathRollLast',
      'firePot',
      'warDrum',
      'fireLine',
      'ashTempest',
      'emberCleave',
      'crossbowBolt',
      'burningLeap',
      'fishSpear',
      'spearRush',
      'poleJab',
      'poleVault',
      'oarSweep',
      'oarChop',
      'guardianRoar',
      'clubSlam',
      'floodWave',
      'clubSweep',
      'floodStamp',
      'blockThrow',
      'highWater',
      'churning',
      'lionPaw',
      'lionSlam',
      'lionRoots',
      'lionPounce',
      'lionRoar',
      'lionWakeRoar',
      'lionPerch',
      'lionDrop',
      'lionTrial',
      'lionCall',
      'lionBound',
      'lionClimb',
      'lionCross',
      'lionStone',
      'lionAsleep',
      'lionWake',
      'lionStunned',
      'lionSpent',
      'vaultIn',
      'poleHop',
      'beatSpan',
      'apArrives',
      'apSwoop',
      'hairLash',
      'hairLashTwice',
      'apWisps',
      'lightsOut',
      'stoneFall',
      'falseLights',
      'apCaught',
      'apFound',
      'apTurns',
      'prowSwing',
      'prowRush',
      'falseNagaBite',
      'falseNagaPeck',
      'hotShots',
      'droneCall',
      'droneCalls',
      'bladeTail',
      'overheats',
      'ventsBlow',
      'burntOut',
      'deepGlide',
      'leapCall',
      'poolLeap',
      'leapCalls',
      'leapOut',
      'leapBack',
      'leapRise',
      'slabsGo',
      'overload',
      ...Object.keys(KRUT_MOVES),
      ...Object.keys({ ...HIVE_TITAN_MOVES, ...WALL_MOVES, ...QUARRY_MOVES }),
    ]);
  });

  it('give every enemy type a basic, lunge and ranged move that exists', () => {
    for (const def of Object.values(ENEMY_TYPES)) {
      for (const id of [def.attackMove, def.lungeMove, def.rangedMove].filter(Boolean)) {
        expect(ENEMY_MOVES[id], `${def.name}: ${id}`).toBeDefined();
      }
    }
  });
});
