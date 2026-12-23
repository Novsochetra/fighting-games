import { afterEach, describe, expect, it } from 'vitest';
import { missionAt } from '../../../../src/data/missions/index.js';
import { createPainter } from '../../../../src/render/painter.js';
import { drawLakeProps } from '../../../../src/render/scene/lake-props.js';
import { loadLakeSprites } from '../../../../src/render/scene/lake-sprites.js';
import { FakeImage } from '../../../support/fake-image.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const sheets = loadLakeSprites({ createImage: () => new FakeImage(), baseUrl: '' });
const FIRST = missionAt(0);
const [ZONE] = FIRST.zones;
const { lakeProps } = FIRST;
const { scene } = ZONE;

// the sheets two fences of the first road's first zone are drawn from, in the light of a scene
function sheetsIn(name) {
  Object.assign(ZONE, { scene: name });
  FIRST.lakeProps = 'bengMealea';
  const { context, log } = createRecordingContext(null);
  const fences = [120, 30].map((at) => ({ x: ZONE.left + at, y: 184, hits: 0, shake: 0 }));
  const game = { missionIndex: 0, tickCount: 1, breakables: [], fences, fallingPlanks: [] };
  drawLakeProps(createPainter(context), { game, sheets, cameraX: ZONE.left });

  return log
    .filter((line) => line.startsWith('drawImage'))
    .map((line) => /img\((.+?)\)/.exec(line)[1]);
}

afterEach(() => {
  FIRST.lakeProps = lakeProps;
  Object.assign(ZONE, { scene });
});

describe('the thickets of the court', () => {
  it('are two, and no two alike: the one farther in has a picture of its own', () => {
    expect(sheetsIn('sanctuary')).toEqual(['bm-thicket-parted.png', 'bm-thicket.png']);
  });

  it('are the only fences with one: raiders bind theirs all the same way', () => {
    expect(sheetsIn('roofs')).toEqual(['bm-fence-roof.png', 'bm-fence-roof.png']);
  });
});
