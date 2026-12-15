import { RENDER_SCALE } from '../../../../src/config.js';
import { PLATFORM_SPRITES } from '../../../../src/data/platform-sprites.js';
import { TILE } from '../../../../src/render/tiles/tile-cells.js';
import { legLength, legTopOf } from '../../../../src/render/scene/platforms.js';

// a deck the game draws by another means (a lift, a boat) is picked by its walk line
const LINE = 6;

function artBox(deck, { art, layers }) {
  const left = Math.round(deck.x + (deck.width - art.image.width) / 2);
  const box = { left, top: deck.y - art.walk, width: art.image.width, height: art.image.height };

  return { box, mask: { image: art.image, sx: 0, sy: 0 }, layer: layers.art };
}

// the box runs down to the end of the longer leg, so a click on a leg picks it
function stiltBox(deck, { sprite, image, terrain, layers }) {
  const top = Math.round(deck.y - sprite.topY / RENDER_SCALE);
  const legTop = legTopOf(deck, { image, sprite });
  const legs = sprite.legs.map((legX) => legLength(deck, { terrain, legX, legTop }));
  const bottom = Math.max(legTop, legTop + Math.max(...legs));
  const box = { left: deck.x, top, width: image.width / RENDER_SCALE, height: bottom - top };

  return { box, layer: layers.art };
}

// `layers` are the draw order's places for a deck's own picture (`art`) and its walk line (`line`)
export function deckBox(deck, { art, sheets, terrain, layers }) {
  if (art?.ready && !art.ride) {
    return artBox(deck, { art, layers });
  }

  const sprite = PLATFORM_SPRITES[deck.kind];
  if (sprite && sheets?.ready[deck.kind]) {
    return stiltBox(deck, { sprite, image: sheets.images[deck.kind], terrain, layers });
  }

  const depth = deck.kind === 'tile' ? (deck.depth ?? TILE) : LINE;

  return {
    box: { left: deck.x, top: deck.y, width: deck.width, height: depth },
    layer: layers.line,
  };
}
