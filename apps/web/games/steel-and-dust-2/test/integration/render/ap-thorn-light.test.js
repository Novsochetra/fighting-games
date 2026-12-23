import { afterEach, describe, expect, it } from 'vitest';
import { drawApThornLight } from '../../../src/render/fighters/ap-thorn-light.js';
import { createPainter } from '../../../src/render/painter.js';
import { fenceSprite } from '../../../src/render/scene/lake-props.js';
import { startMove } from '../../../src/sim/fighters/actions.js';
import { apCourt } from '../../support/ap-court.js';
import { createRecordingContext } from '../../support/recording-canvas.js';
import { runTicks } from '../../support/test-game.js';

let leave = () => {};
afterEach(() => leave());

function swoopOver(caughtBy) {
  const court = apCourt({ at: 100 });
  ({ leave } = court);
  const { game } = court;
  runTicks(game, 360);
  startMove(game, game.boss, 'apSwoop');
  runTicks(game, 20);
  game.boss.ai.swoop.caughtBy = caughtBy(game);

  return game;
}

// every sheet of light it asks for, and what it draws of them
function lit(game, times = 1) {
  const canvases = [];
  const createCanvas = (width, height) => {
    const canvas = { width, height, recordingId: () => 'lit' };
    canvas.getContext = () => createRecordingContext(canvas).context;
    canvases.push(canvas);

    return canvas;
  };

  const { context, log } = createRecordingContext(null);
  const painter = createPainter(context, createCanvas);
  const { name } = fenceSprite(game, game.fences[0]);
  const image = { width: 174, height: 34, recordingId: () => 'thorns' };
  const sheets = { images: { [name]: image }, ready: { [name]: true } };

  for (let i = 0; i < times; i++) {
    drawApThornLight(painter, { game, sheets });
  }

  return { log, canvases: canvases.filter(({ width }) => width === image.width) };
}

describe('the thorns that will catch her', () => {
  it('light up while she shows the way she will come, from a sheet made once', () => {
    const game = swoopOver(({ fences }) => fences[0]);
    const { log, canvases } = lit(game, 3);

    expect(log.filter((line) => line.startsWith('drawImage(lit'))).toHaveLength(3);
    expect(canvases).toHaveLength(2);
  });

  it('are dark again once she dives, and where none will catch her', () => {
    const game = swoopOver(({ fences }) => fences[0]);
    game.boss.moveTime = game.boss.move.startup;
    expect(lit(game).log).toEqual([]);
    leave();

    expect(lit(swoopOver(() => null)).log).toEqual([]);
  });
});
