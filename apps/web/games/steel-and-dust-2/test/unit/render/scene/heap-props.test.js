import { afterEach, describe, expect, it } from 'vitest';
import { LAKE_PROP_SETS } from '../../../../src/data/lake-prop-sets.js';
import { LAKE_SPRITES } from '../../../../src/data/lake-sprites.js';
import { missionAt } from '../../../../src/data/missions/index.js';
import { createPainter } from '../../../../src/render/painter.js';
import { drawLakeProps } from '../../../../src/render/scene/lake-props.js';
import { loadLakeSprites } from '../../../../src/render/scene/lake-sprites.js';
import { FakeImage } from '../../../support/fake-image.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const sheets = loadLakeSprites({ createImage: () => new FakeImage(), baseUrl: '' });
const FIRST = missionAt(0);
const { lakeProps } = FIRST;
const SET = LAKE_PROP_SETS.bengMealea;

function drawing(props) {
  FIRST.lakeProps = 'bengMealea';
  const { context, log } = createRecordingContext(null);
  const world = { missionIndex: 0, tickCount: 1, breakables: [], fences: [], fallingPlanks: [] };
  drawLakeProps(createPainter(context), { game: { ...world, ...props }, sheets, cameraX: 0 });

  return log;
}

const pictures = (props) =>
  drawing(props)
    .filter((line) => line.startsWith('drawImage'))
    .map((line) => [/img\((.+?)\)/.exec(line)[1], Number(line.split(',')[1])]);

afterEach(() => {
  FIRST.lakeProps = lakeProps;
});

describe("Beng Mealea's stores", () => {
  it('are never two alike side by side: every other one of a kind is another thing', () => {
    const jars = [60, 160, 260].map((x) => ({ kind: 'jar', x, y: 184, shake: 0 }));
    const crate = { kind: 'crate', x: 210, y: 184, shake: 0 };
    const [first, second] = [SET.breakables, SET.stores].map((name) => LAKE_SPRITES[name].file);
    const sheetsOf = pictures({ breakables: [...jars, crate] }).map(([file]) => file);

    expect(sheetsOf).toEqual([first, second, first, first]);
  });

  it('are drawn from a sheet of their own where they name one, and still take their turn', () => {
    const named = [undefined, 'bmFinds', undefined];
    const jars = named.map((sheet, i) => ({
      kind: 'jar',
      x: 60 + i * 90,
      y: 184,
      shake: 0,
      sheet,
    }));
    const files = [SET.breakables, 'bmFinds', SET.breakables].map(
      (name) => LAKE_SPRITES[name].file,
    );

    expect(pictures({ breakables: jars }).map(([file]) => file)).toEqual(files);
  });
});

describe("Beng Mealea's fences and spans", () => {
  it('stand in the light of their zone, and are a thicket in the court', () => {
    const [zone] = FIRST.zones;
    const { scene } = zone;
    const looks = ['causeway', 'roofs', 'passages', 'sanctuary'].map((name) => {
      Object.assign(zone, { scene: name });

      return pictures({ fences: [{ x: zone.left + 20, y: 184, hits: 0, shake: 0 }] })[0][0];
    });
    Object.assign(zone, { scene });

    expect(looks).toEqual([
      'bm-fence-moat.png',
      'bm-fence-moat.png',
      'bm-fence-moat.png',
      'bm-thicket.png',
    ]);
  });

  it('let the boards of a dropped span lie where they landed, and nothing of one over water', () => {
    const { file, frameWidth, lands } = LAKE_SPRITES[SET.planks];
    const dropped = { x: 100, y: 152, state: 'gone', time: 20 };
    expect(pictures({ fallingPlanks: [dropped] })).toEqual([]);
    expect(pictures({ fallingPlanks: [{ ...dropped, lies: 200 }] })).toEqual([
      [file, lands.frame * frameWidth],
    ]);
  });

  it('draw a span in the light of its zone, and a run from the sheet of its length', () => {
    const [zone] = FIRST.zones;
    const { scene } = zone;
    const span = { y: 152, state: 'whole', time: 0 };
    const lay = (count) =>
      Array.from({ length: count }, (_, place) => ({ ...span, x: 100 + place * 64, place }));
    const files = (count) => pictures({ fallingPlanks: lay(count) }).map(([file]) => file);

    expect(files(1)).toEqual(['bm-planks-moat.png']);
    expect(files(2)).toEqual(Array(2).fill('bm-planks-field-run.png'));
    expect(pictures({ fallingPlanks: lay(2) })[1][1]).toBe(8 * 66);

    Object.assign(zone, { scene: 'roofs' });
    const onRoof = pictures({ fallingPlanks: [{ ...span, x: zone.left + 20 }] });
    Object.assign(zone, { scene });
    expect(onRoof[0][0]).toBe('bm-planks-field.png');
  });
});
