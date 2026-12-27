import { LAKE_PROP_SETS } from '../data/lake-prop-sets.js';
import { drawCrates, isSeen } from './scene/crate.js';
import { drawLakeFrame } from './scene/lake-sprites.js';
import { scenePalette } from './scene/scene-palette.js';

// a road whose prop set has a crate (`crate`: its frames whole and broken) has that one, and leaves what
// is left of it lying, a low one in the frames of `lowCrate`; any other the box in its theme's look, or a painted one from among the pieces
// that dress the road (`paintedCrate`)
export function drawRoadCrates(painter, { game, view, mission, backdrop, cameraX }) {
  const props = LAKE_PROP_SETS[mission.lakeProps ?? 'lake'];
  const { crate: frames, lowCrate = frames, breakables: name } = props;
  const sheets = view.lakeSheets;
  if (!frames) {
    const look = scenePalette(mission.theme).crate;
    const art = backdrop?.tiles?.dress?.[mission.paintedCrate];
    drawCrates(painter, game.crates, { cameraX, look, game, sheets, art });
    return;
  }

  for (const { x, y, broken, low } of game.crates.filter((crate) => isSeen(crate, cameraX))) {
    const [whole, left] = low ? lowCrate : frames;
    drawLakeFrame(painter.context, sheets, { name, frame: broken ? left : whole, x, y });
  }
}
