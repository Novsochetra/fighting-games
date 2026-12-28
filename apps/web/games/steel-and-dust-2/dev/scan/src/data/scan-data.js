import { TILE } from '../../../../src/render/tiles/tile-cells.js';
import { groundData } from './ground-data.js';
import { pictureData, pictureName } from './picture-data.js';
import { thingData } from './thing-data.js';
import { walkData } from './walk-data.js';
import { waterData } from './water-data.js';

// what the mission's own specs and the game's own code say of the road, never read off the pictures
export function scanData({ game, view, mission, backdrop }) {
  const water = waterData(game.terrain, mission.length);
  const things = thingData({ mission, view, backdrop }, water);

  return {
    tile: mission.zones.some(({ tiles }) => tiles) ? TILE : null,
    ground: groundData(mission),
    walk: walkData(mission, game.terrain),
    water,
    things: things.map(({ file, ...thing }) => ({ ...thing, picture: pictureName(file) })),
    pictures: pictureData({ backdrop, things }),
  };
}
