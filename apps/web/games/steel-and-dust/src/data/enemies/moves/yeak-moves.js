import { defineMove } from '../../moves/define-move.js';

// where his club comes down: `clubLands` names the ticks and what the blow sends out over the stones
const SLAM_FRAMES = [0, 8, 16, 24, 36, 50, 54, 58, 76, 92];

const slam = (spec) =>
  defineMove({
    frames: [54, 6, 48],
    damage: 16,
    hitbox: [8, -16, 50, 16],
    knockback: [3, -4],
    knockdown: true,
    armor: true,
    sheltered: true,
    strip: 'slam',
    drips: [[16, 50]],
    cuts: { at: 48, sprite: 'yeakSlam', ahead: 12, up: 6 },
    frameAt: SLAM_FRAMES,
    ...spec,
  });

export const YEAK_MOVES = {
  guardianRoar: defineMove({
    name: 'Guardian Roar',
    frames: [14, 46, 18],
    damage: 0,
    hitbox: null,
    armor: true,
    quiet: true,
    calm: true,
    roarsAt: 16,
    strip: 'highWater',
    frameOrder: [0, 7, 8, 9, 10, 0],
    frameAt: [0, 8, 14, 28, 46, 64],
  }),
  clubSlam: slam({ name: 'Club Slam', clubLands: { at: [54], sends: 'ring' } }),
  floodWave: slam({ name: 'Flood Wave', lane: 320, clubLands: { at: [54], sends: 'wave' } }),
  clubSweep: defineMove({
    name: 'Club Sweep',
    frames: [48, 8, 34],
    damage: 13,
    hitbox: [0, -14, 57, 6],
    knockback: [3.4, -3.2],
    knockdown: true,
    strip: 'attack',
    lane: 'reach',
    sheltered: true,
    cuts: { at: 45, sprite: 'yeakSweep', ahead: 4, up: 11 },
    frameAt: [0, 8, 18, 30, 40, 48, 53, 60, 70, 80],
  }),
  floodStamp: defineMove({
    name: 'Flood Stamp',
    frames: [34, 42, 26],
    damage: 0,
    hitbox: null,
    stamps: { at: 34, spots: [0, -54, 54], delay: 44, every: 14 },
    frameAt: [0, 10, 18, 34, 42, 54, 86],
  }),
  blockThrow: defineMove({
    name: 'Block Throw',
    frames: [58, 6, 38],
    damage: 0,
    hitbox: null,
    lobs: true,
    frameAt: [0, 8, 16, 26, 32, 38, 44, 50, 55, 58, 66, 86],
  }),
  highWater: defineMove({
    name: 'High Water',
    frames: [48, 74, 18],
    damage: 0,
    hitbox: null,
    armor: true,
    calm: true,
    roarsAt: 74,
    strikesFlood: 48,
    drips: [[16, 48]],
    frameOrder: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    frameAt: [0, 8, 16, 26, 42, 48, 54, 68, 74, 90, 106],
  }),
  // named for the great churning on Angkor's walls, where the giants pull the naga: three slams, a
  // wave each way from every one, and time enough between two to jump again
  churning: defineMove({
    name: 'Churning of the Flood',
    frames: [70, 134, 66],
    damage: 0,
    hitbox: null,
    armor: true,
    bossUltimate: true,
    sheltered: true,
    roarsAt: 10,
    calloutUp: 60,
    lane: 320,
    laneBothWays: true,
    clubLands: { at: [70, 134, 198], sends: 'waves', strikes: 14 },
    wadesBetween: {
      during: [
        [84, 124],
        [148, 188],
      ],
      turnsAt: [102, 166],
      pace: 0.7,
    },
    drips: [
      [40, 66],
      [102, 130],
      [166, 194],
    ],
    strip: 'highWater',
    frameOrder: [
      7, 8, 9, 1, 2, 3, 4, 11, 12, 13, 1, 2, 3, 4, 11, 12, 13, 1, 2, 3, 4, 11, 12, 13, 14,
    ],
    frameAt: [
      0, 8, 20, 40, 48, 56, 66, 70, 74, 92, 102, 110, 118, 130, 134, 138, 156, 166, 174, 182, 194,
      198, 202, 246, 258,
    ],
  }),
};
