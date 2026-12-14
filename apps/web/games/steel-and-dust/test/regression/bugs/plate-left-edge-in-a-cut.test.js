import { describe, expect, it } from 'vitest';
import { KOH_RONG_SCENES } from '../../../src/data/backdrops/koh-rong-scenes.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { drawZonePlates } from '../../../src/render/scene/zone-plates.js';

// Bug: past Koh Rong's beach, with the village and the pier's soft cut ahead, only those two plates
// are drawn; the village's plate starts at its stretch's left edge (world 1602) and drifts at 0.03,
// so from camera ≈ 1500 to 1588 it stood 1 to 3 px in from the screen's left and the road's own sky
// showed down the screen's whole left edge (round 9, row 1)
const mission = MISSIONS.find((one) => one.theme === 'kohRong');
const PLATE_WIDTH = 504;

const plates = Object.fromEntries(
  Object.entries(KOH_RONG_SCENES).map(([name, scene]) => [
    name,
    {
      cutAt: scene.cutAt,
      cutBlend: scene.cutBlend ?? 0,
      plate: scene.plate && {
        ...scene.plate,
        ready: true,
        image: { width: PLATE_WIDTH, height: 216, scene: name },
      },
    },
  ]),
);

function columnContext(columns) {
  let matrix = { scale: 1, move: 0 };
  let clip = [-Infinity, Infinity];
  let rects = [];
  const saved = [];
  const shown = {};
  const methods = {
    save: () => saved.push({ matrix, clip }),
    restore: () => ({ matrix, clip } = saved.pop()),
    translate: (x) => (matrix = { ...matrix, move: matrix.move + matrix.scale * x }),
    scale: (x) => (matrix = { ...matrix, scale: matrix.scale * x }),
    beginPath: () => (rects = []),
    rect: (x, y, width) => rects.push([x, x + width].map((at) => matrix.move + matrix.scale * at)),

    clip: () => {
      const lefts = rects.map((rect) => Math.min(...rect));
      const rights = rects.map((rect) => Math.max(...rect));
      clip = [Math.max(clip[0], Math.min(...lefts)), Math.min(clip[1], Math.max(...rights))];
    },

    drawImage: (image, ...args) => {
      const [x, width] = args.length > 4 ? [args[4], args[6]] : [args[0], image.width];
      const [from, to] = [x, x + width]
        .map((at) => matrix.move + matrix.scale * at)
        .sort((left, right) => left - right);
      for (const column of columns) {
        const inside = column >= Math.max(from, clip[0]) && column < Math.min(to, clip[1]);
        shown[column] = inside ? image.scene : shown[column];
      }
    },
  };

  const context = new Proxy(
    {},
    { get: (target, name) => methods[name] ?? target[name] ?? (() => {}) },
  );

  return { context, shown };
}

describe("the far plate at the screen's left edge past a soft cut", () => {
  it("is the same scene's at the first column as at the fifth, from camera 1500 to 1600", () => {
    for (let cameraX = 1500; cameraX <= 1600; cameraX += 4) {
      const { context, shown } = columnContext([0, 4]);

      drawZonePlates({ context }, () => {}, { mission, zoneScenes: { byName: plates }, cameraX });

      expect(shown[0], `camera ${cameraX}`).toBe(shown[4]);
    }
  });
});
