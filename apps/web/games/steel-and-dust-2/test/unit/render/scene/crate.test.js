import { describe, expect, it } from 'vitest';
import { CRATE_COLORS } from '../../../../src/art/scene-colors.js';
import { PAINTED_THEMES } from '../../../../src/art/painted-themes/index.js';
import { createPainter } from '../../../../src/render/painter.js';
import { drawCrates } from '../../../../src/render/scene/crate.js';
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
