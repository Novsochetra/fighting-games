import { RENDER_SCALE, VIEW_HEIGHT, VIEW_WIDTH } from '../../config.js';
import { createCameraTransform } from '../camera-transform.js';
import { drawScene } from '../draw-scene.js';
import { drawZoneScenes } from '../scene/zone-scenes.js';
import { drawFighters } from '../draw-fighters.js';
import { clipAboveKitLine } from './arrival-kit.js';

// how a ride's art draws the zone left and the zone ahead: whoever waits in the zone ahead is seen as it
// comes, or he would be there all at once where the ride ends
export const bandLook = (art, { isAhead, kitLine }) => ({
  openAir: Boolean(art?.openAir),
  grounded: Boolean(art?.carryLayers),
  kitLine: isAhead ? kitLine : null,
  waiting: isAhead,
});

// each zone is drawn whole, as the camera saw it, shifted down (or up) the screen and cut to its
// own screen's height, so neither paints over the shaft between them. Under open sky (`openAir`)
// a band carries only what stands on its ground, uncut, so nothing ends on a straight line in the
// air, and what hangs off it a screen away still rides with it; its sky is laid apart and still
// (open-sky.js); a ride that asks (`carryLayers`) has each band carry the layers that stand on its
// zone's ground (`grounded`), so the zone left takes them away with it and the zone ahead brings
// its own, and nothing comes or goes at either end of the ride; an arriving band stops at its
// ride's `kitLine`, the shaft's painting carrying on under it
export function drawZoneBand(painter, { view, scene, cameraX, offsetY, openAir, ...band }) {
  if (Math.abs(offsetY) >= VIEW_HEIGHT * (openAir ? 2 : 1)) {
    return;
  }

  const { context } = painter;
  context.save();
  context.setTransform(RENDER_SCALE, 0, 0, RENDER_SCALE, 0, 0);
  if (!openAir) {
    context.beginPath();
    context.rect(0, offsetY, VIEW_WIDTH, VIEW_HEIGHT);
    context.clip();
  } else {
    clipAboveKitLine(context, band.kitLine ?? null);
  }

  const setLayer = createCameraTransform(context, scene.game, offsetY);
  if (openAir && band.grounded) {
    drawZoneScenes(painter, setLayer, { ...scene, cameraX, riding: 'grounded' }, 'back');
  }

  const look = { riders: false, sky: !openAir };
  drawScene(painter, { view, setLayer, scene: { ...scene, cameraX }, ...look });
  if (band.waiting) {
    drawWaiting(painter, { view, scene, cameraX, setLayer });
  }

  context.restore();
}

// the loot is left out, as the zone's own scene has drawn it, and so are the raiders who came aboard,
// as they are drawn with the heroes they ride with
function drawWaiting(painter, { view, scene, cameraX, setLayer }) {
  const { game } = scene;
  const fighters = game.fighters.filter(({ side, onRide }) => side === 'enemy' && !onRide);
  if (fighters.length) {
    setLayer(-cameraX, true);
    drawFighters(painter, { game: { ...game, fighters, loot: [], chests: [] }, view, cameraX });
  }
}

// what hangs in front of the zone left (its scene's fronts: leaves, a plant at the court's edge)
// sinks away with its band in front of the heroes when the ride's art asks for it
// (`carryFronts`), so nothing goes as the ride sets off
export function drawBandFronts(painter, { scene, cameraX, offsetY, riding = false }) {
  if (Math.abs(offsetY) >= VIEW_HEIGHT * 2) {
    return;
  }

  const { context } = painter;
  context.save();
  const setLayer = createCameraTransform(context, scene.game, offsetY);
  drawZoneScenes(painter, setLayer, { ...scene, cameraX, riding }, 'front');
  context.restore();
}

const RISE_TICKS = 30;
const RISE = 48;
const DROP = 72;

// the zone ahead's would come down as a band of leaves cut off in mid-air, so over the ride's last
// ticks its near fronts come in from the screen's own edges instead: the grass at its foot from
// below, the leaves over it from above
export function drawArrivingFronts(painter, { scene, ride, zone }) {
  const left = ride.length - ride.time;
  if (left > RISE_TICKS) {
    return;
  }

  const away = Math.max(0, left) / RISE_TICKS;
  const { cameraX, offsetY } = zone;
  const rising = offsetY + Math.round(away * RISE);
  const dropping = offsetY - Math.round(away * DROP);
  drawBandFronts(painter, { scene, cameraX, offsetY: rising, riding: 'near' });
  drawBandFronts(painter, { scene, cameraX, offsetY: dropping, riding: 'overhead' });
}

const CLEAR = 120;

// a fall takes the zone left up past the heroes, and what grows at the screen's foot would end on a
// straight line under it: it is shaken down out of sight while the floor braces instead, and the
// leaves overhead up
function drawClearingFronts(painter, { scene, ride, zone }) {
  const gone = ride.time / ride.brace;
  if (gone >= 1) {
    return;
  }

  const away = Math.round(gone * gone * CLEAR);
  const { cameraX, offsetY } = zone;
  drawBandFronts(painter, { scene, cameraX, offsetY: offsetY + away, riding: 'near' });
  drawBandFronts(painter, { scene, cameraX, offsetY: offsetY - away, riding: 'overhead' });
}

// the fronts of the zones at a ride's two ends, for a ride that asks (`carryFronts`: true, 'standing'
// to have the zone left take only what stands in it, 'clear' to have its own out of the way before it
// sets off, or { speed, arriving }: the zone left's at a `speed` of its band's own scroll, as they are
// nearer than its ground, and `arriving: false` where the zone ahead has none to bring in)
export function drawRideFronts(painter, { scene, ride, art, zones }) {
  if (!art?.carryFronts) {
    return;
  }

  const [left, ahead] = zones;
  const { speed = 1, arriving = true } = art.carryFronts;
  if (art.carryFronts === 'clear') {
    drawClearingFronts(painter, { scene: { ...scene, hung: art.overhead }, ride, zone: left });
  } else {
    const riding = art.carryFronts === 'standing' && 'standing';
    drawBandFronts(painter, { scene, ...left, offsetY: Math.round(left.offsetY * speed), riding });
  }

  if (arriving) {
    drawArrivingFronts(painter, { scene, ride, zone: ahead });
  }
}
