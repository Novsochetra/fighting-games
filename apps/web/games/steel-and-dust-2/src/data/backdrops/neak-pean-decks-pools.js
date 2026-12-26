// the Four Pools' own decks, `walk` the surface's row in each picture: the giant's root, the
// raiders' stage, the three lengths of the bridge that sags over the emptied pool, and the central
// pool's lotuses
export const NEAK_PEAN_POOLS_DECKS = Object.fromEntries(
  [
    ['poolRoot', 12],
    ['poolDredge', 23],
    ['poolBridgeA', 14],
    ['poolBridgeB', 20],
    ['poolBridgeC', 14],
    ['poolLotusLeft', 0],
    ['poolLotusRight', 0],
  ].map(([name, walk]) => [name, { file: `decks/${name}`, walk }]),
);
