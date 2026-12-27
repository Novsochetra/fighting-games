import { roadStands } from './road-stands.js';
import { drawSceneAir, zonesHaveAir } from './scene-air.js';
import { scenePalette } from './scene-palette.js';

// it lies on the ground of the zone that is drawn: on a ride the game's own camera is on its way to
// the next one
const onGround = (scene) => ({
  ...scene,
  game: { ...scene.game, camera: { ...scene.game.camera, x: scene.cameraX } },
  stands: roadStands({ ...scene, tiles: scene.backdrop.tiles }),
});

// air that belongs to the road itself, drawn on the world, so it goes with the ground on a ride: what
// runs down its walls or swims before them (the `road` plane), over its tiles and under its lights;
// what goes by along the ground, behind the jars and posts on it (`along`: a gust's curls), and the
// light of flames on what is behind those who pass before them (`wall`), under and over its painted
// shade; and what lights the decks and all that stands there but never bleaches who stands before the
// lamp (`behind`), under the fighters
export function drawRoadAir(painter, scene, plane) {
  if (!zonesHaveAir(scene.backdrop, plane)) {
    return;
  }

  const { context } = painter;
  const colors = scenePalette(scene.mission.theme).ambient;
  context.save();
  context.translate(scene.cameraX, 0);
  drawSceneAir(painter, { scene: plane === 'along' ? onGround(scene) : scene, colors, plane });
  context.restore();
}
