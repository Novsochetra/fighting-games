// each piece of a frame is six numbers of its entry: [x, y, width, height, left, top], where it is in
// the packed sheet and where it sat in its frame. Most frames are one piece, the False Naga's are
// cut across into bands (tools/sheet_bands.py)
const NUMBERS = 6;

function readPieces(entry) {
  const pieces = [];
  for (let i = 0; i < entry.length; i += NUMBERS) {
    const [sx, sy, width, height, left, top] = entry.slice(i, i + NUMBERS);
    pieces.push({ sx, sy, width, height, left, top });
  }

  return pieces;
}

function putTogether(pieces) {
  if (pieces.length === 1) {
    return pieces;
  }

  const left = Math.min(...pieces.map((piece) => piece.left));
  const top = Math.min(...pieces.map((piece) => piece.top));
  const width = Math.max(...pieces.map((piece) => piece.left + piece.width)) - left;
  const height = Math.max(...pieces.map((piece) => piece.top + piece.height)) - top;
  const parts = pieces.map((piece) => ({ ...piece, x: piece.left - left, y: piece.top - top }));
  const [first] = pieces;

  return [{ ...first, left, top, width, height, parts }];
}

// every raider is drawn some times over in every frame of a fight, so what is read of the atlas is kept
function kept(read) {
  const known = new WeakMap();

  return (entry) => {
    if (!known.has(entry)) {
      known.set(entry, read(entry));
    }

    return known.get(entry);
  };
}

export const framePieces = kept(readPieces);

// a copy in other colours is one picture, however many pieces its frame is cut into
export const wholeFrame = kept((entry) => putTogether(framePieces(entry)));
