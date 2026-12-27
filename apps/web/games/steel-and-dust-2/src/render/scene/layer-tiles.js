import { VIEW_WIDTH } from '../../config.js';
import { rolledBy } from './layer-rolls.js';

// a layer lines up with the road where the screen's middle is, so the scenes of two zones meet
// at the road between them whatever their drift
const MIDDLE = VIEW_WIDTH / 2;

// whole copies of the layer side by side, as many as fit the span at its drift, so one never
// runs on into the next zone's; a layer lines up with the road at the screen's middle, or, in a
// zone a ride reaches or for a layer that says so (`anchor: 'zone'`), with its left edge on the
// screen's left as the zone starts.
// `shiftX` moves a layer that far along from there
export function layerTiles(layer, span, cameraX, anchored = null) {
  const width = layer.image.width;
  const start =
    (anchored === null
      ? (span.from - cameraX) * layer.parallax + MIDDLE * (1 - layer.parallax)
      : (anchored - cameraX) * layer.parallax) + (layer.shiftX ?? 0);
  const count = layer.once
    ? 1
    : Math.max(1, Math.floor(((span.to - span.from) * layer.parallax) / width));

  return Array.from({ length: count }, (_, i) => Math.round(start + i * width)).filter(
    (x) => x < VIEW_WIDTH && x + width > 0,
  );
}

// a layer that drifts on its own (`drift`, px a tick, + to the right: a sea of cloud) moves while
// the camera holds, each copy followed by the next so no gap opens
function driftedTiles(layer, tiles, tick) {
  if (!layer.drift) {
    return tiles;
  }

  const width = layer.image.width;
  const shift = (((tick * layer.drift) % width) + width) % width;

  return tiles.flatMap((x) => [Math.round(x + shift), Math.round(x + shift - width)]);
}

// where the layer's copies lie: a storm that rolls over the sky is that much further on
export function placedTiles({ layer, span, zone, anchored }, { cameraX, tick }) {
  const rolled = rolledBy(layer, cameraX - zone.left);
  const tiles = driftedTiles(layer, layerTiles(layer, span, cameraX, anchored), tick);

  return tiles.map((tile) => tile + rolled);
}
