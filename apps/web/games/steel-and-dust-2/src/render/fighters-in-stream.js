import { drawFightersOnRoad } from './fighters-on-road.js';
import { drawStreamBehind } from './scene/bat-stream/draw-stream.js';
import { drawFires } from './scene/bat-stream/fires.js';
import { drawSmokeClouds } from './scene/bat-stream/smoke.js';

// the fighters with what a zone of bats has round them: the stream and its fires behind them, the
// smoke of a pot over them; on a ride only the fires and the smoke are the road's (`riders` false)
export function drawFightersInStream(painter, { riders, ...scene }) {
  const { game, backdrop, cameraX } = scene;
  const bats = backdrop?.bats;
  if (riders) {
    drawStreamBehind(painter, bats, { game, cameraX });
  }

  drawFires(painter, bats, { game, cameraX });
  drawFightersOnRoad(painter, { ...scene, riders });

  drawSmokeClouds(painter, bats, game);
}
