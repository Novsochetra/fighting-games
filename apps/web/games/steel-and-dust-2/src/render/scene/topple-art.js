import { loadBackdropImage } from './backdrop-image.js';

// a strip of frames side by side, each `frame` big with its `foot` on the thing's own spot; what
// shares a file shares its picture
function stripLoader(loaders, folder) {
  const loaded = new Map();

  const load = (strip) => {
    if (!strip) {
      return null;
    }

    const { over } = strip;
    if (!loaded.has(strip.file)) {
      loaded.set(strip.file, loadBackdropImage(loaders, `${folder}/${strip.file}.png`));
    }

    return { ...strip, piece: loaded.get(strip.file), ...(over && { over: load(over) }) };
  };

  return load;
}

// the pictures of what a road's heroes can fell (`topples`, by its `look`), with the shores that hold
// it up (`shores`, where each is a timber of its own) and the rubble one that leaves no bridge breaks into
export function loadTopples(loaders, { folder, topples }) {
  if (!topples) {
    return null;
  }

  const load = stripLoader(loaders, folder);

  return Object.fromEntries(
    Object.entries(topples).map(([look, art]) => [
      look,
      {
        ...load(art),
        left: load(art.left && { ...art, file: art.left }),
        shore: load(art.shore),
        shores: art.shores?.map(load),
        leftShore: load(art.leftShore && { ...art.shore, file: art.leftShore }),
        rubble: load(art.rubble),
        leftRubble: load(art.leftRubble && { ...art.rubble, file: art.leftRubble }),
      },
    ]),
  );
}

export function topplePieces(topples) {
  const strips = Object.values(topples ?? {}).flatMap((art) => [
    art,
    art.left,
    art.shore,
    ...(art.shores ?? []),
    art.leftShore,
    art.rubble,
    art.leftRubble,
  ]);

  const shown = strips.filter(Boolean).flatMap((strip) => [strip, strip.over]);

  return [...new Set(shown.filter(Boolean).map((strip) => strip.piece))];
}
