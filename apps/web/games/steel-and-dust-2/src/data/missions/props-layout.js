import { RENDER_SCALE } from '../../config.js';
import { PROP_SPRITES } from '../prop-sprites.js';
import { groundAt } from './terrain.js';

// the way in stands behind the hero's start: the road's own door turned round, or on a road with
// no door of its own, the last road's way out
const ENTRY_X = 10;

// a road whose light is far from the last one's lays its way in in its own light
const ENTRY_LIGHTS = {
  entryAtNight: 'NightOut',
  entryInMist: 'MistOut',
  entryAtDusk: 'DuskOut',
  entryAtDawn: 'DawnOut',
};

function entry(spec, { terrain }) {
  if (!spec.entry) {
    return [];
  }

  const light = Object.keys(ENTRY_LIGHTS).find((key) => spec[key]);
  const kind = light ? spec.entry.replace(/Out$/, ENTRY_LIGHTS[light]) : spec.entry;

  return [{ kind, x: ENTRY_X, y: groundAt(terrain, ENTRY_X) }];
}

function endWall(spec, { length, terrain }) {
  // the road ends where the screen's edge cuts the closing wall, so its doorway stands at the edge
  const { paintedRight, feetX } = PROP_SPRITES[spec.endWall];
  const x = length - (paintedRight - feetX) / RENDER_SCALE;

  return { kind: spec.endWall, x, y: groundAt(terrain, x) };
}

// a set piece stands at `at` in its zone (by index), its feet on the road there
function pieces(spec, { terrain, zones }) {
  return (spec.pieces ?? []).map(({ kind, zone, at }) => {
    const x = zones[zone].left + at;

    return { kind, x, y: groundAt(terrain, x) };
  });
}

// the painted layers dress the road, so the only pieces set on it are the way in, the mission's own
// set pieces and the door or wall that closes it
export function layoutProps(spec, road) {
  return [...entry(spec, road), ...pieces(spec, road), endWall(spec, road)];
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

// a doorway on the road: the opening the hero goes through, whether it is a door's black hole, and
// a door's steps up to it
export function doorwayOf(wall) {
  const sprite = PROP_SPRITES[wall.kind];
  const { opening, dark = false, side = false, steps } = sprite.doorway;
  const [left, top, right, bottom] = opening.map((pixels) => pixels / RENDER_SCALE);
  const x = leftOf(wall) + left;
  const shown = { x, y: topOf(wall) + top, width: right - left, height: bottom - top };
  const rise = side ? sprite.feetY / RENDER_SCALE - bottom : 0;
  const doorway = { wall, dark, side, rise, left: x, right: x + shown.width, opening: shown };

  return steps ? { ...doorway, steps: stepsOf(wall, steps, shown.y + shown.height) } : doorway;
}

// a wall and its broken sprite are one picture, whole and smashed, each set on the road by its own
// feet, so the broken one goes over the same columns the whole one stood on
function brokenOpen({ kind, x, y }) {
  const broken = `${kind}Broken`;
  const shift = (PROP_SPRITES[kind].feetX - PROP_SPRITES[broken].feetX) / RENDER_SCALE;

  return { kind: broken, x: x - shift, y };
}

// the hero leaves a cleared road by walking into its door, which stands open, or by smashing its
// closing wall open and going in at its doorway
export function layoutWayOut(wall) {
  if (PROP_SPRITES[wall.kind].doorway) {
    return { face: leftOf(wall), doorway: doorwayOf(wall), standsOpen: true };
  }

  const broken = brokenOpen(wall);
  const face = leftOf(wall) + (PROP_SPRITES[wall.kind].face ?? 0) / RENDER_SCALE;

  return { face, broken, doorway: doorwayOf(broken), standsOpen: false };
}

// and comes onto the next road out of the doorway of its way in, standing at its start
export function layoutWayIn(spec, props) {
  return spec.entry ? doorwayOf(props[0]) : null;
}

// the closing wall is always the last piece set on the road
export function propsShown(mission, wallSmashed) {
  return wallSmashed ? [...mission.props.slice(0, -1), mission.wayOut.broken] : mission.props;
}
