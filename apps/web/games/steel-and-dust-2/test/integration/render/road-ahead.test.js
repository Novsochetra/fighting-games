import { beforeEach, describe, expect, it } from 'vitest';
import { VIEW_WIDTH } from '../../../src/config.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { drawChangedFrame } from '../../../src/render/draw-changed-frame.js';
import { layRoadAhead } from '../../../src/render/tiles/road-ahead.js';
import { selectMission, startPlay } from '../../../src/sim/stage/flow.js';
import { createLateView } from '../../support/late-images.js';
import { createTestGame, runTicks } from '../../support/test-game.js';

const kohKer = MISSIONS.find((mission) => mission.theme === 'kohKer');
const bokor = MISSIONS.find((mission) => mission.theme === 'bokor');

let game;
let view;
let log;
let images;

function start(mission) {
  selectMission(game, mission.index);
  startPlay(game);
  runTicks(game, 2);
}

function drawAt(cameraX) {
  game.camera.x = cameraX;
  view.drawnTick = null;
  drawChangedFrame(game, view);
}

const laidOf = (mission) => [...(view.backdrops[mission.theme].tiles?.laid.values() ?? [])];
const stretchAt = (from) => laidOf(kohKer).find(({ stretch }) => stretch.from === from);
const sizesOf = (mission) => laidOf(mission).map(({ canvas }) => canvas?.width ?? 0);

beforeEach(() => {
  const late = createLateView();
  game = createTestGame();
  ({ view, log, images } = late);
  start(kohKer);
  drawChangedFrame(game, view);
  images.loadAll();
});

describe('the tiled ground ahead', () => {
  it('is laid a step a frame while the road before it is played, before it comes into view', () => {
    drawAt(600);
    const ahead = laidOf(kohKer)[1];
    let frames = 1;
    while (ahead.steps && frames < 200) {
      drawAt(600);
      frames += 1;
    }

    expect(ahead.stretch.from).toBeGreaterThan(600 + VIEW_WIDTH);
    expect(ahead.steps).toBeNull();
    expect(frames).toBeGreaterThan(5);
  });

  it('is never shown half laid: one that comes into view too soon is finished first', () => {
    drawAt(600);
    drawAt(600);
    const { stretch, steps } = laidOf(kohKer)[1];
    log.length = 0;
    drawAt(stretch.from - 100);
    const shown = log.filter((call) => call.startsWith(`drawImage(canvas(`));

    expect(steps).not.toBeNull();
    expect(stretchAt(stretch.from).steps).toBeNull();
    expect(shown).toContainEqual(
      expect.stringContaining(stretchAt(stretch.from).canvas.recordingId()),
    );
  });

  it('comes out the same laid in steps, at once, and laid again after it was let go', () => {
    const middle = kohKer.zones[1].left + 300;
    drawAt(middle);
    const atOnce = laidOf(kohKer)[0].canvas.recordingId();

    drawAt(kohKer.zones[3].left + 300);
    expect(laidOf(kohKer)[0].canvas).toBeNull();

    for (let i = 0; i < 200; i++) {
      drawAt(kohKer.zones[2].left - 100 + VIEW_WIDTH);
    }

    drawAt(middle);
    expect(laidOf(kohKer)[0].canvas.recordingId()).toBe(atOnce);
  });
});

describe('the tiled ground left behind', () => {
  it('is let go, the sizes of its canvases with it, and never more than a few are kept', () => {
    for (let x = 0; x < kohKer.length; x += 96) {
      drawAt(x);
      const last = laidOf(kohKer).filter(({ canvas }) => canvas?.width);
      expect(last.length).toBeLessThanOrEqual(3);
    }

    expect(sizesOf(kohKer)[0]).toBe(0);
  });

  it('is let go once a ride has left it, but not while the ride still shows it', () => {
    drawAt(600);
    const { stretch } = laidOf(kohKer)[0];
    drawAt(stretch.to - 200);
    game.camera.x = stretch.to + 50;
    Object.assign(game.stage, { roadFrom: stretch.to, exit: { phase: 'ride' } });
    layRoadAhead(view, game);
    expect(sizesOf(kohKer)[0]).toBeGreaterThan(0);

    game.stage.exit = null;
    layRoadAhead(view, game);
    expect(sizesOf(kohKer)[0]).toBe(0);
  });

  it('is let go whole once another mission is played', () => {
    drawAt(600);
    const { canvas } = laidOf(kohKer)[0];
    start(bokor);
    drawAt(0);
    images.loadAll();
    drawAt(0);

    expect(canvas.width).toBe(0);
  });

  it('is kept for a new run over it, though what lives on it starts afresh', () => {
    drawAt(600);
    const { canvas, live } = laidOf(kohKer)[0];
    game.terrain = { ...game.terrain, platforms: [...game.terrain.platforms] };
    drawAt(600);

    expect(laidOf(kohKer)[0].canvas).toBe(canvas);
    expect(laidOf(kohKer)[0].live).toEqual(live);
    expect(laidOf(kohKer)[0].live[0]).not.toBe(live[0]);
  });

  it('is laid again without a ledge that gave way', () => {
    drawAt(600);
    const { canvas, stretch } = laidOf(kohKer)[0];
    const ledge = game.terrain.platforms.find(
      (deck) => deck.kind === 'tile' && !deck.bare && deck.x < stretch.to,
    );
    const platforms = game.terrain.platforms.filter((deck) => deck !== ledge);
    game.terrain = { ...game.terrain, platforms };
    drawAt(600);

    expect(ledge).toBeDefined();
    expect(laidOf(kohKer)[0].canvas).not.toBe(canvas);
    expect(canvas.width).toBe(0);
  });
});
