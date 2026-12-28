import { BANTEAY_CHHMAR_ECLIPSE } from '../../src/data/backdrops/banteay-chhmar-eclipse.js';
import { loadEclipse } from '../../src/render/scene/eclipse/load-eclipse.js';
import { createPixelCanvas } from './pixel-canvas.js';

export const STONE = '#606060';
export const FLOOR = 150;

export const stonePicture = (width, height, color = STONE) => {
  const canvas = createPixelCanvas(width, height);
  const context = canvas.getContext('2d');
  context.fillStyle = color;
  context.fillRect(0, 0, width, height);

  return canvas;
};

// a level floor of stone at FLOOR under open air, one stretch wide, as the tiles lay it
function laidRoad({ width, placed }) {
  const canvas = createPixelCanvas(width, 216);
  const context = canvas.getContext('2d');
  context.fillStyle = STONE;
  context.fillRect(0, FLOOR, width, 216 - FLOOR);

  const stretch = { from: 0, to: width };

  return { stretch, canvas, height: 216, pieces: { placed, lights: [], live: [] }, steps: null };
}

const levelTerrain = (width) => ({ heights: Array(width).fill(FLOOR), platforms: [] });

export function litRoad({ phase = 1, lights = [], placed = [], heroX = 200, width = 800 } = {}) {
  const terrain = levelTerrain(width);
  const laid = new Map([[0, laidRoad({ width, placed })]]);
  const game = {
    tickCount: 1000,
    lootTime: 0,
    clearTime: 0,
    terrain,
    fighters: [{ side: 'player', x: heroX, y: FLOOR, state: 'idle' }],
    stage: { sun: { from: phase, to: phase, at: 0, ticks: 0 }, zoneIndex: 0 },
  };
  const zone = { scene: 'sanctuary', left: 0, right: width, lights };

  return {
    game,
    mission: { theme: 'banteayChhmar', zones: [zone] },
    backdrop: {
      eclipse: loadEclipse({ createCanvas: createPixelCanvas }, BANTEAY_CHHMAR_ECLIPSE),
      tiles: { laid, decks: {} },
    },
    cameraX: 0,
  };
}
