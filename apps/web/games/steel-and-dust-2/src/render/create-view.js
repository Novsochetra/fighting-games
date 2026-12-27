import { loadEnemySprites } from './fighters/enemy-sheets.js';
import { createHeroSheets } from './fighters/hero-sheets.js';
import { loadFxSheets } from './fx/fx-sheets.js';
import { loadHudFrames } from './hud/hud-frames.js';
import { createPainter } from './painter.js';
import { loadLootSheets } from './scene/loot-sheets.js';
import { loadBoatSprites } from './scene/boats.js';
import { loadLakeSprites } from './scene/lake-sprites.js';
import { loadPlatformSprites } from './scene/platforms.js';
import { loadPropSprites } from './scene/props/prop-sprites.js';

// everything the renderer keeps between frames; a road's pictures may be made another way than the
// sprites (`createRoadImage`), as it has thousands of small ones and a sheet is few and large
export function createView({
  context,
  createCanvas,
  createImage,
  createRoadImage = createImage,
  baseUrl,
}) {
  context.imageSmoothingEnabled = false;
  const view = {
    painter: createPainter(context, createCanvas),
    backdrops: {},
    loaders: { createImage, createCanvas, baseUrl },
    roadLoaders: { createImage: createRoadImage, createCanvas, baseUrl },
    roadsKeptFor: null,
    roadSheets: { mission: null, needed: [], upcoming: [] },
    enemySheets: loadEnemySprites({ createImage, createCanvas, baseUrl }),
    fxSheets: loadFxSheets({ createImage, createCanvas, baseUrl }),
    propSheets: loadPropSprites({ createImage, baseUrl }),
    platformSheets: loadPlatformSprites({ createImage, baseUrl }),
    boatSheets: loadBoatSprites({ createImage, baseUrl }),
    lakeSheets: loadLakeSprites({ createImage, baseUrl }),
    hudFrames: loadHudFrames({ createImage, baseUrl }),
    lootSheets: loadLootSheets({ createImage, baseUrl }),
    shownScore: 0,
    shownCoins: 0,
    loadingFrames: 0,
    drawnTick: null,
    laidRoad: null,
    vignette: null,
    diamonds: new Map(),
    mosaic: null,
    edgeCopy: null,
  };
  createHeroSheets(view);

  return view;
}
