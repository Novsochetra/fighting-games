import { loadBackdropImage } from '../scene/backdrop-image.js';

const picture = (loaders, folder, name) =>
  name ? loadBackdropImage(loaders, `${folder}/${name}.png`) : null;

// the lift that carries the heroes, or the floor that drops them: lit while it waits for them,
// and a picture of its own from a share of the ride on (`frames`)
function loadCarrier(loaders, folder, carrier = {}) {
  return {
    ...carrier,
    picture: picture(loaders, folder, carrier.name),
    lit: picture(loaders, folder, carrier.lit),
    rested: picture(loaders, folder, carrier.rested),
    swings: carrier.swings && {
      ...carrier.swings,
      pictures: carrier.swings.names.map((name) => picture(loaders, folder, name)),
    },
    braced: picture(loaders, folder, carrier.braced),
    rope: picture(loaders, folder, carrier.rope),
    frames: (carrier.frames ?? []).map((frame) => ({
      ...frame,
      picture: picture(loaders, folder, frame.name),
    })),
  };
}

// a floor that gives in pieces of its own, and the puffs of dust out of its cracks
const loadBreaks = (loaders, folder, breaks) =>
  breaks && {
    pieces: breaks.pieces.map((piece) => ({
      ...piece,
      picture: picture(loaders, folder, piece.name),
    })),
    puffs: breaks.puffs.map((name) => picture(loaders, folder, name)),
  };

function loadShaft(loaders, folder, shaft) {
  return {
    height: shaft.height,
    endsAtArrival: Boolean(shaft.endsAtArrival),
    arrivalSky: shaft.arrivalSky ?? 0,
    seams: shaft.seams ?? true,
    water: shaft.water,
    plates: (shaft.plates ?? []).map((plate) =>
      typeof plate === 'string'
        ? picture(loaders, folder, plate)
        : Object.assign(picture(loaders, folder, plate.name), plate),
    ),
    layers: shaft.layers.map((layer) => ({
      ...layer,
      picture: picture(loaders, folder, layer.name),
      frames: (layer.frames ?? []).map((name) => picture(loaders, folder, name)),
    })),
  };
}

// a road's rides between its zones, by the name a zone's `exit` gives as its `art`
export function loadRides(loaders, spec) {
  const rides = Object.entries(spec.rides ?? {}).map(([name, ride]) => [
    name,
    {
      ...ride,
      carrier: loadCarrier(loaders, spec.folder, ride.carrier),
      hole: picture(loaders, spec.folder, ride.hole),
      holeShaft: picture(loaders, spec.folder, ride.holeShaft),
      breaks: loadBreaks(loaders, spec.folder, ride.breaks),
      sack: picture(loaders, spec.folder, ride.sack),
      opening: ride.opening && {
        shaft: picture(loaders, spec.folder, ride.opening.shaft),
        curb: picture(loaders, spec.folder, ride.opening.curb),
      },
      shaft: loadShaft(loaders, spec.folder, ride.shaft ?? { height: 0, layers: [] }),
    },
  ]);

  return Object.fromEntries(rides);
}

export function ridePieces(rides) {
  return Object.values(rides ?? {}).flatMap(
    ({ carrier, shaft, hole, holeShaft, breaks, opening, sack }) => [
      hole,
      holeShaft,
      ...(breaks ? [...breaks.pieces.map((piece) => piece.picture), ...breaks.puffs] : []),
      opening?.shaft,
      opening?.curb,
      carrier.picture,
      carrier.lit,
      carrier.rested,
      ...(carrier.swings?.pictures ?? []),
      carrier.braced,
      carrier.rope,
      ...carrier.frames.map((frame) => frame.picture),
      ...shaft.plates,
      ...shaft.layers.flatMap((layer) => [layer.picture, ...layer.frames]),
      sack,
    ],
  );
}

export const isDrawable = (piece) => Boolean(piece?.ready && piece.image.width > 0);
