import { robbedShare } from '../../sim/bosses/false-naga-light.js';
import { drawLayerPicture } from './layer-warp.js';

// a picture of the scenery may have a second palette for as long as a boss holds the light of the place
// (`robbed`, the same picture under another name; `robs`, how many ticks after the rest it changes): what
// is drawn of it now, each with how much of it shows
export function tonesOf(piece, game) {
  const share = piece?.robbed?.ready ? robbedShare(game, piece.robs) : 0;

  return [
    ...(share < 1 ? [{ piece, alpha: 1 }] : []),
    ...(share > 0 ? [{ piece: piece.robbed, alpha: share }] : []),
  ];
}

export function drawLayerTones(context, layer, at) {
  if (!layer.robbed) {
    drawLayerPicture(context, layer, at);
    return;
  }

  const veil = context.globalAlpha;
  for (const { piece, alpha } of tonesOf(layer, at.game)) {
    context.globalAlpha = veil * alpha;
    drawLayerPicture(context, piece, at);
  }

  context.globalAlpha = veil;
}

const AIRS = ['ambient', 'whileLit', 'phaseTwo', 'afterBoss'];
const known = new WeakMap();

// every zone of a road is asked in every frame, so its scene is looked through once
export function airGoesWithLight(scene) {
  if (!known.has(scene)) {
    const air = AIRS.flatMap((name) => scene[name] ?? []);
    known.set(
      scene,
      air.some(({ underLight }) => underLight),
    );
  }

  return known.get(scene);
}

const SHOWS = { gold: (share) => 1 - share, robbed: (share) => share };

// loops that belong to the light of the place (`underLight: 'gold'`) go out with it, and others stand in
// for them (`'robbed'`)
export function airUnderLight(effects, game) {
  return effects.flatMap((effect) => {
    const share = SHOWS[effect.underLight]?.(robbedShare(game)) ?? 1;
    if (share >= 1) {
      return [effect];
    }

    const loops = effect.loops.map((loop) => ({ ...loop, alpha: (loop.alpha ?? 1) * share }));

    return share > 0 ? [{ ...effect, loops }] : [];
  });
}
