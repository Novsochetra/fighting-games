import { describe, expect, it } from 'vitest';
import { drawStrike, strikePhase } from '../../../../src/render/scene/ambient/strike.js';
import { createPainter } from '../../../../src/render/painter.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';
import { drawnPieces, fakeFx } from './fx-fakes.js';

const MAST = { kind: 'strike', x: 200, y: 40, period: 300, hum: 60 };
const colors = { strike: ['#fff', '#58f'], rain: '#ccc' };

function phasesOver(effect, ticks) {
  return Array.from({ length: ticks }, (_, tick) => strikePhase(effect, tick));
}

const PAINTED = ['fx-bolt-a', 'fx-bolt-b', 'fx-orb', 'fx-arc-a', 'fx-arc-b', 'fx-crawl'];

function logged(effect, tick, sprites = null) {
  const { context, log } = createRecordingContext(null);
  drawStrike(createPainter(context), { effect, tick, cameraX: 100, colors, sprites });

  return log;
}

const drawn = (effect, tick) => logged(effect, tick).filter((call) => call.startsWith('fillRect('));

const firstTick = (effect, want) =>
  phasesOver(effect, 3000).findIndex((phase) => phase && want(phase));

describe('a bolt on a mast', () => {
  it('hums once a period, then strikes, the same moment every time', () => {
    const phases = phasesOver(MAST, 300);
    const hums = phases.filter((phase) => phase?.hum !== undefined);
    const strikes = phases.filter((phase) => phase?.bolt !== undefined);

    expect(hums).toHaveLength(60);
    expect(strikes).toHaveLength(18);
    expect(phasesOver(MAST, 300)).toEqual(phases);
    expect(hums.at(-1).hum).toBeGreaterThan(hums[0].hum);
  });

  it('draws nothing between strikes, a glow on the tip while it hums, the bolt and a flash as it falls', () => {
    const phases = phasesOver(MAST, 300);
    const quiet = phases.findIndex((phase) => !phase);
    const hum = phases.findIndex((phase) => phase?.hum !== undefined);
    const bolt = phases.findIndex((phase) => phase?.bolt === 0);

    expect(drawn(MAST, quiet)).toEqual([]);
    expect(drawn(MAST, hum).length).toBe(2);
    expect(drawn(MAST, bolt).some((call) => call === 'fillRect(0,0,384,216)')).toBe(true);
  });
});

describe('a painted bolt on a mast', () => {
  const sprites = fakeFx(PAINTED);
  const crawling = { ...MAST, crawl: { x: 190, from: 60, to: 110 } };

  it('falls laid on over its dark edge, with the orb on the tip and the crawl down the chain', () => {
    const tick = firstTick(crawling, (phase) => phase.bolt === 0);
    const pieces = drawnPieces(logged(crawling, tick, sprites));

    expect(pieces.filter((piece) => piece.endsWith('-edge'))).toHaveLength(4);
    expect(pieces).toEqual(expect.arrayContaining(['fx-orb', 'fx-crawl']));
    expect(logged(crawling, tick, sprites)).toContain('globalCompositeOperation=source-over');
  });

  it('takes the other bolt on the next strike', () => {
    const boltOf = (tick) =>
      drawnPieces(logged(MAST, tick, sprites)).find((piece) => /^fx-bolt-.$/.test(piece));
    const first = firstTick(MAST, (phase) => phase.bolt === 0);

    expect(boltOf(first)).not.toEqual(boltOf(first + MAST.period));
  });

  it('has arcs jump on the mast only in the last ticks of the hum', () => {
    const arcsAt = (left) => {
      const tick = firstTick(MAST, (phase) => phase.left === left);

      return drawnPieces(logged(MAST, tick, sprites)).filter((piece) => piece.startsWith('fx-arc'));
    };

    expect(arcsAt(50)).toEqual([]);
    expect(arcsAt(10).length).toBeGreaterThanOrEqual(2);
  });
});
