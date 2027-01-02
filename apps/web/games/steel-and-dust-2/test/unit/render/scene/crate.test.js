import { describe, expect, it } from 'vitest';
import { CRATE_COLORS } from '../../../../src/art/scene-colors.js';
import { PAINTED_THEMES } from '../../../../src/art/painted-themes/index.js';
import { LAKE_PROP_SETS } from '../../../../src/data/lake-prop-sets.js';
import { LAKE_SPRITES } from '../../../../src/data/lake-sprites.js';
import { MISSIONS } from '../../../../src/data/missions/index.js';
import { createPainter } from '../../../../src/render/painter.js';
import { drawRoadCrates } from '../../../../src/render/road-crates.js';
import { drawCrates } from '../../../../src/render/scene/crate.js';
import { sketchContext } from '../../../support/flood-art.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const CRATE = { x: 100, y: 184 };

function recorded(crates, look) {
  const { context, log } = createRecordingContext(null);
  drawCrates(createPainter(context), crates, { cameraX: 0, look });

  return log.join('\n');
}

describe('ration crates', () => {
  it('keep the plain orange box where the theme has no look of its own', () => {
    expect(recorded([CRATE])).toContain(CRATE_COLORS.wood);
    expect(recorded([CRATE], null)).toBe(recorded([CRATE]));
  });

  it("wear the boards of the mission's own crates where its theme names them", () => {
    const { crate: look } = PAINTED_THEMES.samborPreiKuk;
    const log = recorded([CRATE], look);

    for (const color of Object.values(look)) {
      expect(log).toContain(color);
    }

    expect(log).not.toContain(CRATE_COLORS.wood);
  });

  it('are left out once broken or out of view', () => {
    expect(recorded([{ ...CRATE, broken: true }])).toBe(recorded([]));
    expect(recorded([{ ...CRATE, x: 900 }])).toBe(recorded([]));
  });
});

describe('a painted crate', () => {
  function drawnWith(art) {
    const context = sketchContext();
    context.beginPath = context.moveTo = context.lineTo = context.stroke = () => {};
    drawCrates(createPainter(context), [CRATE], { cameraX: 0, art });

    return context.drawn;
  }

  const painted = { ready: true, image: { name: 'crate', width: 19, height: 18 } };

  it("is a mission's own picture, its foot on the crate's row", () => {
    expect(drawnWith(painted)).toMatchObject([{ name: 'crate', at: [91, 167] }]);
  });

  it('gives way to the plain crate where a mission has none, or it has not loaded', () => {
    expect(drawnWith().length).toBeGreaterThan(4);
    expect(drawnWith({ ...painted, ready: false })).toEqual(drawnWith());
  });
});

const OWN = MISSIONS.findIndex(({ lakeProps }) => LAKE_PROP_SETS[lakeProps]?.crate);
const LOW = MISSIONS.findIndex(({ lakeProps }) => LAKE_PROP_SETS[lakeProps]?.lowCrate);
const PLAIN = MISSIONS.findIndex(({ lakeProps }) => !lakeProps);

function drawnOn(missionIndex, broken, low = false) {
  const pictures = [];
  let filled = 0;
  const context = new Proxy(
    { drawImage: (image, sx) => pictures.push(sx), fillRect: () => filled++ },
    { get: (target, name) => target[name] ?? (() => {}), set: () => true },
  );
  const { breakables } = LAKE_PROP_SETS[MISSIONS[missionIndex].lakeProps ?? 'lake'];
  const sheets = { ready: { [breakables]: true }, images: { [breakables]: {} } };
  const game = {
    missionIndex,
    crates: [
      { x: 100, y: 200, broken, low },
      { x: 900, y: 200 },
    ],
  };
  const view = { lakeSheets: sheets };
  const mission = MISSIONS[missionIndex];
  drawRoadCrates(createPainter(context), { game, view, mission, cameraX: 0 });

  return { frames: pictures.map((sx) => sx / LAKE_SPRITES[breakables].frameWidth), filled };
}

describe('a crate on the road', () => {
  it('is the plain one, gone once it is broken', () => {
    expect(drawnOn(PLAIN, false)).toMatchObject({ frames: [] });
    expect(drawnOn(PLAIN, false).filled).toBeGreaterThan(0);
    expect(drawnOn(PLAIN, true)).toEqual({ frames: [], filled: 0 });
  });

  it('is the road’s own where it has one, and what is left of it stays', () => {
    const [whole, broken] = LAKE_PROP_SETS[MISSIONS[OWN].lakeProps].crate;

    expect(drawnOn(OWN, false)).toEqual({ frames: [whole], filled: 0 });
    expect(drawnOn(OWN, true)).toEqual({ frames: [broken], filled: 0 });
  });

  it('is a low bowl where the zone asks for one', () => {
    const [whole, broken] = LAKE_PROP_SETS[MISSIONS[LOW].lakeProps].lowCrate;

    expect(drawnOn(LOW, false, true)).toEqual({ frames: [whole], filled: 0 });
    expect(drawnOn(LOW, true, true)).toEqual({ frames: [broken], filled: 0 });
  });
});
