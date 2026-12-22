import { RENDER_SCALE } from '../../config.js';
import { PROP_SPRITES } from '../prop-sprites.js';
import { groundAt } from './terrain.js';

// the way in, the road's own door turned round, stands behind the hero's start
const ENTRY_X = 10;

function entry(spec, { terrain }) {
  return spec.entry ? [{ kind: spec.entry, x: ENTRY_X, y: groundAt(terrain, ENTRY_X) }] : [];
}

function endWall(spec, { length, terrain }) {
  // the road ends where the screen's edge cuts the closing wall, so its doorway stands at the edge
  const { screenEdge, feetX } = PROP_SPRITES[spec.endWall];
  const x = length - (screenEdge - feetX) / RENDER_SCALE;

  return { kind: spec.endWall, x, y: groundAt(terrain, x) };
}

// the painted layers dress the road, so the only pieces set on it are its own door turned round at
// its start, the way in, and that door closing it
export function layoutProps(spec, road) {
  return [...entry(spec, road), endWall(spec, road)];
}

const leftOf = ({ kind, x }) => x - PROP_SPRITES[kind].feetX / RENDER_SCALE;
const topOf = ({ kind, y }) => y - PROP_SPRITES[kind].feetY / RENDER_SCALE;

// a door's steps on the road: they climb from the road at `foot` to its porch at `head`, `rise` up
function stepsOf(wall, [foot, head], sill) {
  const left = leftOf(wall);

  return {
    foot: left + foot / RENDER_SCALE,
    head: left + head / RENDER_SCALE,
    rise: wall.y - sill,
  };
}

// a doorway on the road: the black hole the hero goes through, and the door's steps up to it
export function doorwayOf(wall) {
  const { opening, steps } = PROP_SPRITES[wall.kind].doorway;
  const [left, top, right, bottom] = opening.map((pixels) => pixels / RENDER_SCALE);
  const x = leftOf(wall) + left;
  const shown = { x, y: topOf(wall) + top, width: right - left, height: bottom - top };
  const sill = shown.y + shown.height;

  return {
    wall,
    left: x,
    right: x + shown.width,
    opening: shown,
    steps: stepsOf(wall, steps, sill),
  };
}

// the hero leaves a cleared road by walking into its door, which stands open
export function layoutWayOut(wall) {
  return { face: leftOf(wall), doorway: doorwayOf(wall) };
}

// and comes onto the next road out of that road's own door turned round, standing at its start
export function layoutWayIn(spec, props) {
  return spec.entry ? doorwayOf(props[0]) : null;
}
