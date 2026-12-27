const placed = (load, piece) => ({ ...piece, picture: load(piece.name) });

const loadPieces = (load, { pieces, puffs }) => ({
  pieces: pieces.map((piece) => placed(load, piece)),
  puffs: puffs.map((name) => load(name)),
});

const loadBirds = (load, birds) => ({ ...birds, frames: birds.frames.map((name) => load(name)) });

const loadFrames = (load, floor) => ({
  ...floor,
  frames: floor.frames.map((name) => load(name)),
  birds: floor.birds && loadBirds(load, floor.birds),
  ends: load(floor.ends),
  lip: floor.lip && placed(load, floor.lip),
  burst: placed(load, floor.burst),
  stones: placed(load, floor.stones),
});

// a floor that gives in stone of its own (a ride's `breaks`): in `pieces`, with the puffs of dust out of
// its cracks (broken-floor.js), or in `frames` of the whole of it (framed-floor.js)
export function loadBreaks(load, breaks) {
  if (!breaks) {
    return null;
  }

  return breaks.frames ? loadFrames(load, breaks) : loadPieces(load, breaks);
}

export function breaksPictures(breaks) {
  if (!breaks) {
    return [];
  }

  if (breaks.pieces) {
    return [...breaks.pieces.map((piece) => piece.picture), ...breaks.puffs];
  }

  const { frames, birds, ends, lip, burst, stones } = breaks;

  return [
    ...frames,
    ...(birds?.frames ?? []),
    ...[ends, lip?.picture, burst.picture, stones.picture],
  ];
}
