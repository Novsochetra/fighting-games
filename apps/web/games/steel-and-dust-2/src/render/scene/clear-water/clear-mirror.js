import { VIEW_WIDTH } from '../../../config.js';
import { drawStrip } from '../flood/water-sheet.js';
import { clearFrame } from './clear-art.js';
import { clipTo } from './clear-sheets.js';
import { brokenLine, joined } from './line-cuts.js';

// how many rows under a line show what stands over it, each of them `squash` rows of it
const ROWS = 15;
const SQUASH = 2;
const UNDER = 1;
const ROOM = 16;
const ALPHA = 0.34;
const DRIFT = -0.06;
// px of one stroke of it: finer than this the picture would break up into specks
const CELL = 4;
// a pool narrower than this shows nothing, and no more than so many show at once
const SHORTEST = 24;
const MOST = 3;

const deepOf = (stretches, line) =>
  Math.min(
    ...stretches
      .filter(({ from, to }) => from < line.to && to > line.from)
      .map(({ top, foot }) => foot - top),
  );

// where neither a wall nor any other of the `things` across its line stands in the water: under those
// the thing itself is seen, and a reflection would lie over it
const openOver = (stretches, things) =>
  joined(stretches.filter(({ stands }) => !stands))
    .flatMap((span) => brokenLine(span, things))
    .filter(({ meets }) => !meets);

export function mirrorLines(waters) {
  return waters
    .filter(({ run }) => run.fall === 0)
    .flatMap(({ run, stretches, lines, things }) =>
      lines.flatMap((line) => {
        const span = clipTo(run, line);
        const { flood, row } = run;

        return span
          ? [
              {
                ...span,
                flood,
                row,
                deep: deepOf(stretches, span),
                open: openOver(stretches, things),
              },
            ]
          : [];
      }),
    )
    .sort((one, two) => two.to - two.from - (one.to - one.from));
}

function paneOf({ createCanvas }, width) {
  const canvas = createCanvas(width, ROWS);
  const context = canvas.getContext('2d');
  context.imageSmoothingEnabled = false;

  return { canvas, context };
}

function glassFor(art, slot) {
  if (!art.mirrors.has(slot)) {
    const wide = VIEW_WIDTH + ROOM;
    const coarse = paneOf(art, wide / CELL);
    art.mirrors.set(slot, { ...paneOf(art, wide), coarse, caught: null });
  }

  return art.mirrors.get(slot);
}

function partOn(context, line) {
  const { a: scale, e: x, f: y } = context.getTransform();
  const from = Math.ceil(Math.max(line.from, -x / scale) / CELL) * CELL;
  const end = Math.min(line.to, (context.canvas.width - x) / scale, from + VIEW_WIDTH + ROOM);
  const to = Math.floor(end / CELL) * CELL;

  return { from, to, width: to - from, scale, x, y };
}

function turnOver(context, glass, { line, mask, tick }) {
  const part = partOn(context, line);
  if (!(part.width >= SHORTEST)) {
    return null;
  }

  const { from, width, scale, x, y } = part;
  const tall = ROWS * SQUASH;
  const source = [from * scale + x, (line.row - tall) * scale + y, width * scale, tall * scale];
  const { coarse } = glass;
  coarse.context.globalCompositeOperation = 'copy';
  coarse.context.setTransform(1, 0, 0, -1, 0, ROWS);
  coarse.context.drawImage(context.canvas, ...source, 0, 0, width / CELL, ROWS);

  const { context: pane } = glass;
  pane.globalCompositeOperation = 'copy';
  pane.setTransform(1, 0, 0, 1, 0, 0);
  pane.drawImage(coarse.canvas, 0, 0, width / CELL, ROWS, 0, 0, width, ROWS);

  const { to } = part;
  pane.setTransform(1, 0, 0, 1, -from, 0);
  pane.globalCompositeOperation = 'destination-out';
  drawStrip(pane, mask, { from, to, y: 0, shift: Math.floor(tick * DRIFT) });

  return {
    picture: context.createPattern(glass.canvas, 'no-repeat'),
    from,
    width,
    y: line.row + UNDER,
  };
}

function isStale({ glass, line }) {
  const { caught, line: last } = glass;

  return !caught || last.flood !== line.flood || last.row !== line.row;
}

// reflections caught this few ticks ago with the camera this near are still true enough, and catching
// one costs the frame a copy of itself: so one at a time is caught, and not on every frame
const KEPT_TICKS = 2;
const KEPT_WAY = 6;

function isKept(last, { tick, cameraX }) {
  const age = tick - last?.tick;

  return age >= 0 && age < KEPT_TICKS && Math.abs(last.cameraX - cameraX) <= KEPT_WAY;
}

const earliest = (panes) =>
  panes.reduce((first, pane) => (pane.glass.tick < first.glass.tick ? pane : first));

const nextOf = (panes, art, at) =>
  panes.find(isStale) ?? (isKept(art.mirrored, at) ? null : earliest(panes));

// what the frame shows just over each line, turned over and torn into level strokes: caught before
// the sheets are laid over the feet of what stands there, and laid on them after
export function catchMirrors(context, lines, { art, tick, cameraX }) {
  const mask = clearFrame(art, 'flood-mirror');
  const shown = lines.filter(({ from, to }) => to - from >= SHORTEST).slice(0, MOST);
  if (!shown.length || !mask || !context.getTransform) {
    return [];
  }

  const panes = shown.map((line, slot) => ({ line, glass: glassFor(art, slot) }));
  const next = nextOf(panes, art, { tick, cameraX });
  if (next) {
    const { line, glass } = next;
    const caught = turnOver(context, glass, { line, mask: mask.image, tick });
    Object.assign(glass, { caught, line, tick });
    art.mirrored = { tick, cameraX };
  }

  return panes.filter(({ line, glass }) => glass.caught && glass.line.flood === line.flood);
}

function traceOpen(context, { open, deep }, { from, width }) {
  const foot = Math.min(ROWS, deep);
  context.beginPath();
  for (const span of open) {
    const left = Math.max(span.from, from);
    const wide = Math.min(span.to, from + width) - left;
    if (wide > 0) {
      context.rect(left - from, 0, wide, foot);
    }
  }
}

// one fill for each, however many things stand across it: the graphics chip minds each use of a caught
// picture and not how much of it is used
export function layMirrors(context, panes) {
  context.globalAlpha = ALPHA;
  for (const { glass, line } of panes) {
    const { picture, from, y } = glass.caught;
    context.translate(from, y);
    traceOpen(context, line, glass.caught);
    context.fillStyle = picture;
    context.fill();
    context.translate(-from, -y);
  }

  context.globalAlpha = 1;
}
