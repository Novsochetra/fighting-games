import { describe, expect, it } from 'vitest';
import { breakIntoRubble, finishAutoBack } from '../../../../src/render/tiles/auto-backs.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const back = { from: 100, to: 296, top: 120, bottom: 168 };

function bites(own) {
  const { context, log } = createRecordingContext(null);

  breakIntoRubble(context, own);

  return log
    .filter((call) => call.startsWith('fillRect('))
    .map((call) => call.slice(9, -1).split(','));
}

describe("an autotiled back wall's broken ends", () => {
  it('stand as they are unless the wall is broken off', () => {
    expect(bites(back)).toEqual([]);
  });

  it('crumble in rows of rubble, deepest at the top, from the columns the wall is laid on', () => {
    const rows = bites({ ...back, broken: true });
    const lefts = rows.filter((_, i) => i % 2 === 0);
    const widths = lefts.map(([, , width]) => Number(width));

    expect(rows).toHaveLength(24);
    expect(lefts.every(([x]) => x === '96')).toBe(true);
    expect(widths[0]).toBeGreaterThan(widths.at(-1) + 20);
    expect(new Set(widths).size).toBeGreaterThan(6);
  });

  it('wears the kit top along its top course and stands half way into the kit shade', () => {
    const { context, log } = createRecordingContext(null);

    finishAutoBack(context, { recordingId: () => 'kit' }, { back, shading: { color: 'dark' } });

    expect(log.filter((call) => call.startsWith('drawImage(kit')).length).toBe(13);
    expect(log).toContain('globalAlpha=0.5');
    expect(log).toContain('fillRect(96,120,208,48)');
  });
});
