// The list of all that stands on a zone's ground, taken in the game's page by `strips.mjs`.
import { drawBareRoad, fileOf, laidUnder, sheet } from './strips-page.mjs';
import { watchPictures } from './strips-screens.mjs';

const { window } = globalThis;

// the dressing baked into the ground's own picture, then whatever is drawn over it each frame: decks, doors, jars, birds
function piecesOf({ from, to }) {
  const placed = [from, to - 384].flatMap((cameraX) =>
    laidUnder(cameraX).flatMap(({ laid }) => laid.pieces.placed),
  );
  const dress = placed.map(({ art, left, top, behind }) => ({
    ...{ kind: 'dress', name: art.dressName, file: fileOf(art.image), left, top, behind },
    ...{ width: art.image.width, height: art.image.height },
  }));

  const painter = window.__road.createPainter(sheet(64, 64, null).context, null);
  const cameras = Array.from({ length: Math.ceil((to - from) / 128) }, (_, i) => from + i * 128);
  const drawn = watchPictures(() => cameras.forEach((cameraX) => drawBareRoad(painter, cameraX)));
  const things = drawn.map(({ image, x, y, width, height, part }) => {
    const file = fileOf(image);
    const size = { left: Math.round(x), top: Math.round(y), width, height };

    return { kind: 'thing', name: file.split('/').pop().replace('.png', ''), file, ...size, part };
  });

  const inside = ({ left, width }) => left < to && left + width > from;
  const known = new Map(
    [...things, ...dress]
      .filter(inside)
      .map((piece) => [[piece.file, piece.left, piece.top].join(), piece]),
  );

  return [...known.values()];
}

export const PIECES_PAGE = String(piecesOf);
