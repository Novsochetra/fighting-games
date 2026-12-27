import { describe, expect, it } from 'vitest';
import { LION_HEADS, LION_HEAD_COLORS } from '../../../../src/art/lion-heads.js';
import { drawBossBar } from '../../../../src/render/hud/boss-bar.js';
import { createPainter } from '../../../../src/render/painter.js';
import { textWidth } from '../../../../src/render/text/draw-text.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const NAME_LEFT = 40;

const lion = (kind, id = null) => ({
  kind,
  state: id ? 'attack' : 'idle',
  move: id && { id },
  def: { name: 'Singha' },
  hp: 50,
  maxHp: 100,
  hpLag: 50,
});

function barOf(boss) {
  const { context, log } = createRecordingContext({ width: 384, height: 216 });
  drawBossBar(createPainter(context), boss);

  return log;
}

function colorsOf(boss) {
  const fills = barOf(boss).filter((call) => call.startsWith('fillStyle='));

  return new Set(fills.map((call) => call.slice('fillStyle='.length)));
}

const pairOf = (lead, twin) => Object.assign(lead, { twin });

describe("the pair's heads on their one bar", () => {
  it('are drawn as wide in every row, in colors every state has', () => {
    for (const rows of Object.values(LION_HEADS)) {
      expect(new Set(rows.map((row) => row.length))).toEqual(new Set([20]));
      for (const letter of new Set(rows.join('').replaceAll('.', ''))) {
        Object.values(LION_HEAD_COLORS).forEach((colors) => {
          expect(colors[letter], letter).toBeDefined();
        });
      }
    }
  });

  it('show in their own colors while both are awake, the stone one in grey', () => {
    const awake = colorsOf(pairOf(lion('singha'), lion('singhaMoss')));
    expect(awake).toContain(LION_HEAD_COLORS.singha.M);
    expect(awake).toContain(LION_HEAD_COLORS.singhaMoss.M);
    expect(awake).not.toContain(LION_HEAD_COLORS.stone.M);
    const one = colorsOf(pairOf(lion('singha'), lion('singhaMoss', 'lionStone')));
    expect(one).toContain(LION_HEAD_COLORS.stone.M);
    expect(one).not.toContain(LION_HEAD_COLORS.singhaMoss.M);
  });

  // a phone's Heavy button lies over the far end of the bar
  it('stand right after the name, clear of the buttons of a phone', () => {
    const log = barOf(pairOf(lion('singha'), lion('singhaMoss')));
    const heads = log.slice(log.indexOf(`fillStyle=${LION_HEAD_COLORS.singha.o}`));
    const places = heads
      .filter((call) => call.startsWith('fillRect('))
      .map((call) => Number(call.slice(9).split(',')[0]));
    const nameEnd = NAME_LEFT + textWidth('Singha', 1);

    expect(Math.min(...places)).toBeGreaterThan(nameEnd);
    expect(Math.max(...places)).toBeLessThan(120);
  });

  it('are not there for a boss who stands alone', () => {
    expect(colorsOf(lion('khla'))).not.toContain(LION_HEAD_COLORS.singha.M);
  });
});
