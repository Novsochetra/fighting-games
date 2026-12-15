import { describe, expect, it } from 'vitest';
import { EMPTY_TILE, tileAt } from '../../../../../packages/map/src/tile-grid.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { autoLayer } from '../../../src/render/tiles/auto-grid.js';
import { halfPieces } from '../../../src/render/tiles/auto-pieces.js';
import { TILE } from '../../../src/render/tiles/tile-cells.js';
import { selectMission, startPlay } from '../../../src/sim/stage/flow.js';
import { createTestGame } from '../../support/test-game.js';

const kohKer = MISSIONS.find((mission) => mission.theme === 'kohKer');
const words = (text) => new Set(text.split(' '));

// the pieces that show an open side, by the side
const EDGES = {
  left: words('tl l bl capL riserL halfL halfOne single colT colM colB'),
  right: words('tr r br capR riserR halfR halfOne single colT colM colB'),
  up: words('tl t tr capL capM capR riserL riserR halfL halfM halfR halfOne single colT'),
  down: words('bl b br capL capM capR single colB'),
};

// a zone's grid as its stretch lays it: its ground, its blocks and its tiled ledges
function zoneLayer(game, zone) {
  const ledges = game.terrain.platforms
    .filter((deck) => deck.kind === 'tile' && !deck.bare)
    .map(({ x, y, width, depth = TILE }) => ({
      from: x,
      to: x + width,
      top: y,
      bottom: y + depth,
    }));

  const fromColumn = Math.floor((zone.left - 200) / TILE);
  const toColumn = Math.ceil((zone.right + 200) / TILE);
  const { blocks, materials } = zone.tiles;

  return autoLayer(game.terrain, {
    fromColumn,
    toColumn,
    height: 216,
    masses: [...blocks, ...ledges],
    materials,
  });
}

// every open side of a half row that its pieces do not show as an edge
function bareSides(layer, column, row) {
  const tile = tileAt(layer, column, row);
  const { left, right, lower } = halfPieces(layer, column, row);
  const open = (across, down) => ![null, tile].includes(tileAt(layer, column + across, row + down));
  const checks = [
    ['left', open(-1, 0), [left]],
    ['right', open(1, 0), [right]],
    ['up', !lower && open(0, -1), [left, right]],
    ['down', lower && open(0, 1), [left, right]],
  ];

  return checks
    .filter(([side, isOpen, pieces]) => isOpen && pieces.some((piece) => !EDGES[side].has(piece)))
    .map(([side]) => `${side} at ${(layer.first + column) * TILE},${row * 8}`);
}

describe("Koh Ker's autotiled edges", () => {
  const game = createTestGame();
  selectMission(game, kohKer.index);
  startPlay(game);

  it('show an edge or corner piece on every open side, risers, cave sides and ceilings too', () => {
    for (const zone of kohKer.zones) {
      const layer = zoneLayer(game, zone);
      const bare = [];
      for (let column = 1; column < layer.columns - 1; column++) {
        for (let row = 0; row < layer.rows; row++) {
          const solid = tileAt(layer, column, row) !== EMPTY_TILE;
          bare.push(...(solid ? bareSides(layer, column, row) : []));
        }
      }

      expect(bare, zone.label).toEqual([]);
    }
  });
});
