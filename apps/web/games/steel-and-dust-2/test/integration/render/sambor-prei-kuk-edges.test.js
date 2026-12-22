import { describe, expect, it } from 'vitest';
import { EMPTY_TILE, tileAt } from '../../../../../packages/map/src/tile-grid.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { stripLayer } from '../../../src/render/tiles/auto-grid.js';
import { halfPieces } from '../../../src/render/tiles/auto-pieces.js';
import { TILE } from '../../../src/render/tiles/tile-cells.js';
import { selectMission, startPlay } from '../../../src/sim/stage/flow.js';
import { createTestGame } from '../../support/test-game.js';

const road = MISSIONS.find((mission) => mission.theme === 'samborPreiKuk');
const words = (text) => new Set(text.split(' '));

// the pieces that show an open side, by the side
const EDGES = {
  left: words('tl l bl capL riserL halfL halfOne single colT colM colB'),
  right: words('tr r br capR riserR halfR halfOne single colT colM colB'),
  up: words('tl t tr capL capM capR riserL riserR halfL halfM halfR halfOne single colT'),
  down: words('bl b br capL capM capR halfL halfM halfR halfOne single colB'),
};

function ledgesOf({ platforms }) {
  return platforms
    .filter((deck) => deck.kind === 'tile' && !deck.bare)
    .map(({ x, y, width, depth = TILE }) => ({
      from: x,
      to: x + width,
      top: y,
      bottom: y + depth,
    }));
}

// a zone's grid as its stretch lays it: its ground with its hollows, its blocks and tiled ledges
function zoneLayer(game, zone) {
  const { blocks, materials, hollows } = zone.tiles;

  return stripLayer(game.terrain, {
    fromColumn: Math.floor((zone.left - 150) / TILE),
    toColumn: Math.ceil((zone.right + 150) / TILE),
    height: 216,
    masses: [...blocks, ...ledgesOf(game.terrain)],
    materials,
    hollows,
    openTreads: true,
  });
}

function bareSides(layer, column, row) {
  const { left, right, lower, course } = halfPieces(layer, column, row);
  const open = (across, down) => tileAt(layer, column + across, row + down) === EMPTY_TILE;
  const checks = [
    ['left', open(-1, 0), [left]],
    ['right', open(1, 0), [right]],
    ['up', !lower && open(0, -1), [left, right]],
    ['down', (lower || course.rows === 1) && open(0, 1), [left, right]],
  ];

  return checks
    .filter(([side, isOpen, pieces]) => isOpen && pieces.some((piece) => !EDGES[side].has(piece)))
    .map(([side]) => `${side} at ${(layer.first + column) * TILE},${row * 8}`);
}

function bareIn(layer) {
  const bare = [];
  for (let column = 1; column < layer.columns - 1; column++) {
    for (let row = 0; row < layer.rows; row++) {
      const solid = tileAt(layer, column, row) !== EMPTY_TILE;
      bare.push(...(solid ? bareSides(layer, column, row) : []));
    }
  }

  return bare;
}

describe("Sambor Prei Kuk's edges", () => {
  const game = createTestGame();
  selectMission(game, road.index);
  startPlay(game);

  it.each(road.zones.map((zone) => [zone.label, zone]))(
    'close every open side of %s: walls, caves, hollows, pillars and steps',
    (_, zone) => {
      expect(bareIn(zoneLayer(game, zone))).toEqual([]);
    },
  );
});
