import { describe, expect, it } from 'vitest';
import {
  ACT,
  ACTS,
  GALLOP_PEOPLE_SPRITES,
  PERCHES,
} from '../../../../../src/data/gallop-people.js';
import { STRANDED, TOSS } from '../../../../../src/data/gallop-run.js';
import { createPainter } from '../../../../../src/render/painter.js';
import { actOf, drawStranded } from '../../../../../src/render/scene/gallop/people.js';
import { loadLakeSprites } from '../../../../../src/render/scene/lake-sprites.js';
import { withEverySheet } from '../../../../support/every-sheet.js';
import { FakeImage } from '../../../../support/fake-image.js';
import { gallopParts } from '../../../../support/gallop-game.js';
import { createRecordingContext } from '../../../../support/recording-canvas.js';

const sheets = withEverySheet(loadLakeSprites({ createImage: () => new FakeImage(), baseUrl: '' }));
const lasts = (steps) => steps.reduce((sum, [, ticks]) => sum + ticks, 0);
const shown = (ticks, act) => Array.from({ length: ticks }, (_, tick) => act(tick));
const each = Object.entries(ACTS);

describe('the stranded', () => {
  it.each(each)('%s calls with moves long enough to be seen', (name, { calls }) => {
    const frames = shown(lasts(calls), (tick) =>
      actOf({ thrown: null }, { name, left: 400, tick }),
    );

    expect(new Set(frames).size).toBeGreaterThan(2);
    calls.forEach(([, ticks]) => expect(ticks).toBeGreaterThan(7));
    expect(frames[0]).toBe(calls[0][0]);
    expect(frames.at(-1)).toBe(calls.at(-1)[0]);
  });

  it('are never two in step', () => {
    const [one, other] = [0, 1].map((i) =>
      shown(90, (tick) => actOf({ thrown: null }, { name: 'npBoy', left: 400, tick, i })),
    );

    expect(one).not.toEqual(other);
  });

  it.each(each)('%s gets ready before the throw, and looks after it', (name, { ready, thrown }) => {
    expect(actOf({ thrown: null }, { name, left: ACT.ready - 1, tick: 5 })).toBe(ready);
    expect(actOf({ thrown: 0 }, { name, left: 0, tick: 5 })).toBe(thrown);
    expect(actOf({ thrown: TOSS.ticks - 1 }, { name, left: 0, tick: 5 })).toBe(thrown);
  });

  it.each(each)(
    '%s gives thanks where the thatch hides nobody, and calls after the raft',
    (name, act) => {
      const aboard = { thrown: TOSS.ticks + 30 };
      const frames = shown(lasts(act.thanks), (tick) =>
        actOf({ ...aboard, clear: tick }, { name, left: -100, tick }),
      );
      const after = { ...aboard, clear: lasts(act.thanks) };

      expect(actOf(aboard, { name, left: -60, tick: 0 })).toBe(act.still);
      expect(new Set(frames)).toEqual(new Set(act.thanks.map(([frame]) => frame)));
      expect(actOf(after, { name, left: -200, tick: 0 })).toBe(act.calls[0][0]);
    },
  );

  it('are drawn in cells their sheets have, and turn after the raft as it goes by', () => {
    const facings = [300, -40].map((away) => {
      const { gallop, raft } = gallopParts();
      gallop.stranded = STRANDED.map((one) => ({ ...one, at: away, thrown: null }));
      const { context, log } = createRecordingContext(null);
      drawStranded(createPainter(context), {
        ...{ gallop, raft, sheets, pieces: null },
        ...{ cameraX: raft.x - 80, tick: 0 },
      });

      return log.filter((call) => call.startsWith('scale(-1')).length;
    });
    const who = Object.values(PERCHES).flatMap(({ people }) => people);

    expect(facings).toEqual([who.length, 0]);
    who.forEach(([name]) => {
      const { calls, thanks, ready, thrown } = ACTS[name];
      const used = [...calls, ...thanks].map(([frame]) => frame);
      expect(Math.max(ready, thrown, ...used)).toBeLessThan(GALLOP_PEOPLE_SPRITES[name].frames);
    });
  });
});
