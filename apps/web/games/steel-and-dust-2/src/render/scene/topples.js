import { VIEW_WIDTH } from '../../config.js';
import { TOPPLE, giveOf, toppleProgress, toppleSpan } from '../../data/topples.js';
import { floorBelow } from '../../sim/stage/terrain.js';
import { drawToppleDanger } from './topple-danger.js';
import { overFighters, overShare } from './topple-over.js';
import { lodged, overFrame, shoreFrame } from './topple-shores.js';

// a strip's first frames, before one for each angle of its fall
const STANDING = 0;
const LEANING = 1;
const GIVING = [2, 3];
const FALLING = 4;
// how much of its giving way the first of the two is shown
const GIVING_SHARE = 8 / 22;
const FLAT = 90;

const jolt = (tick) => ((tick >> 1) & 1) * 2 - 1;

function drawStrip(context, strip, { frame, x, y, direction = 1 }) {
  if (!strip?.piece.ready) {
    return;
  }

  const [width, height] = strip.frame;
  const [footX, footY] = strip.foot;
  const { image } = strip.piece;
  const source = [frame * width, 0, width, height];

  if (direction > 0) {
    context.drawImage(image, ...source, x - footX, y - footY, width, height);

    return;
  }

  context.save();
  context.translate(x, y);
  context.scale(-1, 1);
  context.drawImage(image, ...source, -footX, -footY, width, height);
  context.restore();
}

export function fallFrame({ lean, fall }, progress) {
  const angle = lean + (FLAT - lean) * progress;
  const reached = fall.filter((each) => each <= angle).length;

  return FALLING + Math.max(0, reached - 1);
}

export function toppleFrame(topple, art) {
  if (topple.state === 'giving') {
    return GIVING[topple.time < GIVING_SHARE * giveOf(topple) ? 0 : 1];
  }

  if (topple.state === 'falling') {
    return fallFrame(art, toppleProgress(topple));
  }

  return topple.state === 'leaning' ? LEANING : STANDING;
}

function rockOf(topple, tick) {
  const rocking = topple.state === 'leaning' && topple.time < TOPPLE.rock;

  return rocking || topple.state === 'giving' ? jolt(tick) : 0;
}

// one that leaves no bridge comes down on the ground it falls over, which may lie a tread under its foot
const groundUnder = ({ x, y, length, direction }, terrain) =>
  floorBelow(terrain, x + (direction * length) / 2, y);

function drawBody(context, { topple, art, game }) {
  const { x, y, direction, deck } = topple;
  const { tickCount: tick, terrain } = game;
  const sinks = deck ? 0 : (groundUnder(topple, terrain) - y) * toppleProgress(topple);

  drawStrip(context, (direction < 0 && art.left) || art, {
    frame: toppleFrame(topple, art),
    x: x + rockOf(topple, tick),
    y: y + Math.round(sinks),
    direction,
  });
}

function drawCrown(context, { topple, art, game }) {
  const degrees = art.fall[toppleFrame(topple, art) - FALLING];
  const lean = { topple, tall: art.foot[1], degrees };
  overFighters(context, lean, () => drawBody(context, { topple, art, game }));
}

const shoreStrip = ({ direction, shores }, art, shore) =>
  art.shores?.[shores.indexOf(shore)] ?? ((direction < 0 && art.leftShore) || art.shore);

function drawShores(context, { topple, art, terrain }) {
  const { direction } = topple;

  for (const shore of topple.shores.filter(({ trunk }) => !trunk)) {
    const { x, y } = shore;
    const strip = shoreStrip(topple, art, shore);

    if (lodged(shore, { terrain, direction })) {
      drawStrip(context, strip, { frame: shoreFrame(shore), x, y, direction });
    } else if (strip?.over) {
      drawStrip(context, strip.over, { frame: overFrame(shore, strip.over), x, y, direction });
    }
  }
}

function drawRubble(context, { topple, art, terrain }) {
  // the bridge one leaves is drawn with the decks
  if (topple.deck) {
    return;
  }

  const { x, direction } = topple;
  const y = groundUnder(topple, terrain);
  const rubble = (direction < 0 && art.leftRubble) || art.rubble;

  drawStrip(context, rubble, { frame: 0, x, y, direction });
}

const REACH = 64;

function shown({ game, topples, cameraX }) {
  return (game.topples ?? []).flatMap((topple) => {
    const art = topples?.[topple.look];
    const { from, to } = toppleSpan(topple);
    const inView = to > cameraX - REACH && from < cameraX + VIEW_WIDTH + REACH;

    return art && inView ? [{ topple, art }] : [];
  });
}

export function drawTopples(painter, { game, topples, cameraX }) {
  const { context } = painter;
  const { terrain } = game;

  for (const { topple, art } of shown({ game, topples, cameraX })) {
    if (topple.state === 'down') {
      drawShores(context, { topple, art, terrain });
      drawRubble(context, { topple, art, terrain });
      continue;
    }

    if (overShare(topple) < 1) {
      drawBody(context, { topple, art, game });
    }

    drawShores(context, { topple, art, terrain });
    drawToppleDanger(painter, { topple, game });
  }
}

// one coming down passes from behind the fighters to before them, so its crown is drawn after them
export function drawFallingTopples(painter, { game, topples, cameraX }) {
  for (const { topple, art } of shown({ game, topples, cameraX })) {
    if (topple.state === 'falling') {
      drawCrown(painter.context, { topple, art, game });
    }
  }
}
