import { describe, expect, it } from 'vitest';
import { ENEMY_ATLAS } from '../../../../src/data/enemies/atlas/index.js';
import { ENEMY_SPRITES } from '../../../../src/data/enemies/enemy-sprites.js';
import { WAKING, YIELDING } from '../../../../src/data/wall-soldiers.js';
import { createPainter } from '../../../../src/render/painter.js';
import { drawWallPlaces } from '../../../../src/render/wall/wall-places.js';

const KIND = 'stonespear';
const SHEET = {};
const startOf = (parts, name) => {
  const index = parts.findIndex(([part]) => part === name);

  return parts.slice(0, index).reduce((sum, [, ticks]) => sum + ticks, 0) + 1;
};

// which strip a piece of the packed sheet belongs to: it is read from just inside its corner
function stripAt(sx, sy) {
  const { strips } = ENEMY_SPRITES[KIND];
  const isFrom = (piece) => piece && Math.abs(piece[0] - sx) < 2 && Math.abs(piece[1] - sy) < 2;

  return Object.keys(strips).find((strip) => ENEMY_ATLAS[KIND][strips[strip].row].some(isFrom));
}

function recordingContext() {
  const calls = [];
  const context = {
    calls,
    drawImage: (image, sx, sy) => calls.push(image === SHEET ? stripAt(sx, sy) : 'tint'),
    fillRect: () => calls.push('light'),
  };
  for (const name of [
    'save',
    'restore',
    'translate',
    'scale',
    'beginPath',
    'rect',
    'clip',
    'clearRect',
  ]) {
    context[name] = () => {};
  }

  return context;
}

function drawn(place, soldier = null) {
  const context = recordingContext();
  const canvas = () => ({ width: 1, height: 1, getContext: () => recordingContext() });
  const enemySheets = {
    images: { [KIND]: SHEET },
    ready: { [KIND]: true },
    tints: { createCanvas: canvas, frames: new Map() },
  };
  const at = { x: 100, y: 150, kind: KIND, facing: 1, ...place, soldier };
  const game = { wallPlaces: [at], fighters: [], stage: { zoneIndex: 0 } };
  drawWallPlaces(createPainter(context), {
    game,
    view: { enemySheets, backdrops: {} },
    cameraX: 0,
  });

  return context.calls;
}

describe('a soldier in the wall', () => {
  it('is only his carving while he sleeps', () => {
    expect(drawn({ state: 'asleep' })).toEqual(['wall']);
  });

  it('is lit along his edge as he wakes, and stands out of the stone once he is free', () => {
    const waking = (part) => ({ inStone: { parts: WAKING, time: startOf(WAKING, part) + 4 } });

    expect(drawn({ state: 'waking' }, waking('seam'))).toEqual(
      expect.arrayContaining(['wall', 'light', 'seam']),
    );
    expect(drawn({ state: 'empty' }, waking('whole'))).toContain('wake');
    expect(drawn({ state: 'empty' }, waking('step'))).toEqual(['wall']);
  });

  it('fills his shape with light on his way home', () => {
    const home = (part) => ({ goingHome: { parts: YIELDING, time: startOf(YIELDING, part) + 9 } });

    expect(drawn({ state: 'empty' }, home('kneel'))).toEqual(['wall']);
    expect(
      drawn({ state: 'filling' }, home('flight')).filter((call) => call === 'wall'),
    ).toHaveLength(2);
    expect(drawn({ state: 'filling' }, home('settled'))).toContain('seam');
    expect(drawn({ state: 'filling' }, home('settled'))).not.toContain('wake');
  });

  it('is not drawn out of sight', () => {
    expect(drawn({ state: 'asleep', x: 900 })).toEqual([]);
  });
});
