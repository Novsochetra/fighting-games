import { breakableLook, ownSheet } from '../data/breakable-looks.js';
import { LAKE_PROP_SETS } from '../data/lake-prop-sets.js';
import { drawCrates, isSeen } from './scene/crate.js';
import { drawLakeFrame } from './scene/lake-sprites.js';
import { scenePalette } from './scene/scene-palette.js';

function lookOfKind(crate) {
  const { whole, broken } = breakableLook(crate, 0);

  return { name: ownSheet(crate), frame: crate.broken ? broken : whole };
}

function frameIn({ low, broken }, { crate, lowCrate = crate }) {
  const [whole, left] = low ? lowCrate : crate;

  return broken ? left : whole;
}

// a road whose prop set has a crate (`crate`: its frames whole and broken) has that one, and leaves what
// is left of it lying, a low one in the frames of `lowCrate`; any other the box in its theme's look, or a painted one from among the pieces
// that dress the road (`paintedCrate`). One of a breakable's `kind` is drawn as that
export function drawRoadCrates(painter, { game, view, mission, backdrop, cameraX }) {
  const props = LAKE_PROP_SETS[mission.lakeProps ?? 'lake'];
  const { crate: frames, breakables: name } = props;
  const sheets = view.lakeSheets;
  if (!frames) {
    const look = scenePalette(mission.theme).crate;
    const art = backdrop?.tiles?.dress?.[mission.paintedCrate];
    drawCrates(painter, game.crates, { cameraX, look, game, sheets, art });
    return;
  }

  for (const crate of game.crates.filter((one) => isSeen(one, cameraX))) {
    const { x, y } = crate;
    const look = crate.kind ? lookOfKind(crate) : { name, frame: frameIn(crate, props) };
    drawLakeFrame(painter.context, sheets, { ...look, x, y });
  }
}
