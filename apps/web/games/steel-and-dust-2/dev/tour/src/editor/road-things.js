import { BREAKABLE_KINDS } from '../../../../src/data/lake-hazards.js';
import { ownSheet } from '../../../../src/data/breakable-looks.js';
import { LAKE_PROP_SETS } from '../../../../src/data/lake-prop-sets.js';
import { LAKE_SPRITES } from '../../../../src/data/lake-sprites.js';
import { propPicture } from '../../../../src/data/prop-picture.js';
import { deckBox } from './deck-box.js';
import { LAYERS, byZone, thing } from './scene-things.js';

const DECK_LAYERS = { art: LAYERS.art, line: LAYERS.deck };

function spriteThing(spec, { ref, laid }, { sheets, name, frame, layer }) {
  const sprite = LAKE_SPRITES[name];
  const { density = 1 } = sprite;
  const box = {
    left: Math.round(laid.x) - sprite.anchorX / density,
    top: Math.round(laid.y) - sprite.anchorY / density,
    width: sprite.frameWidth / density,
    height: sprite.frameHeight / density,
  };
  const image = sheets?.ready[name] ? sheets.images[name] : null;
  const mask = image ? { image, sx: frame * sprite.frameWidth, sy: 0, density } : null;

  return thing(spec, ref, { box, mask, layer });
}

// one that falls left is drawn turned round, which its mask is not, so a click anywhere in its box
// picks it
function toppleThing(spec, { ref, laid }, topples) {
  const { frame, foot, piece } = topples[laid.look];
  const left = laid.direction < 0 ? laid.x - frame[0] + foot[0] : laid.x - foot[0];
  const box = { left, top: laid.y - foot[1], width: frame[0], height: frame[1] };
  const mask = piece.ready && laid.direction > 0 ? { image: piece.image, sx: 0, sy: 0 } : null;

  return thing(spec, ref, { box, mask, layer: LAYERS.topple });
}

export const toppleThings = (spec, { mission, topples }) =>
  byZone(spec, 'topples', mission.topples ?? [])
    .filter(({ laid }) => topples?.[laid.look])
    .map((found) => toppleThing(spec, found, topples));

export function roadThings(spec, { mission, view, tiles }) {
  const names = LAKE_PROP_SETS[mission.lakeProps ?? 'lake'];
  const sheets = view.lakeSheets;
  const decks = byZone(spec, 'platforms', mission.terrain.platforms).map(({ ref, laid }) =>
    thing(
      spec,
      ref,
      deckBox(laid, {
        art: tiles?.decks?.[laid.kind],
        sheets: view.platformSheets,
        terrain: mission.terrain,
        layers: DECK_LAYERS,
      }),
    ),
  );
  const breakables = byZone(spec, 'breakables', mission.breakables).map((found) =>
    spriteThing(spec, found, {
      sheets,
      name: ownSheet(found.laid) ?? names.breakables,
      frame: BREAKABLE_KINDS[found.laid.kind]?.frame ?? 0,
      layer: LAYERS.breakable,
    }),
  );
  const fences = byZone(spec, 'fences', mission.fences).map((found) =>
    spriteThing(spec, found, {
      sheets,
      name: propPicture(names, 'fence', found.laid),
      frame: 0,
      layer: LAYERS.fence,
    }),
  );

  return [...decks, ...breakables, ...fences];
}
