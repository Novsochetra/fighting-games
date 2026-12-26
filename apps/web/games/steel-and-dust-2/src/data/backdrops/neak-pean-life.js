import { CAUSEWAY_LIFE, EDGE_LIFE, GALLOP_LIFE } from './neak-pean-life-lake.js';
import { CONDUIT_LIFE, POOLS_LIFE } from './neak-pean-life-temple.js';

// life the shared air adds to a zone's scene beside what the zone's own files hold: `ambient` effects,
// `far` ones behind all the scene's layers, `layers` options by a layer's name (`stir`, `airBehind`),
// and whole layers of its own set `behindAll`
export const NEAK_PEAN_LIFE = {
  edge: EDGE_LIFE,
  gallop: GALLOP_LIFE,
  causeway: CAUSEWAY_LIFE,
  pools: POOLS_LIFE,
  conduit: CONDUIT_LIFE,
};

const isFar = (mover) => mover.behindLayers;

// far flocks and haze are asked for among the movers of an air, and go behind the scene's layers
function parted(ambient) {
  const movers = ambient.flatMap((effect) => (effect.movers ?? []).filter(isFar));
  const near = ambient.map((effect) =>
    effect.movers ? { ...effect, movers: effect.movers.filter((mover) => !isFar(mover)) } : effect,
  );

  return { near, behind: movers.length ? [{ kind: 'npLife', movers }] : [] };
}

export function withLife(name, scene) {
  const { ambient = [], far = [], layers = {}, behindAll = [] } = NEAK_PEAN_LIFE[name] ?? {};
  const { near, behind } = parted([...scene.ambient, ...ambient]);

  const [first, ...rest] = scene.layers.map((layer) => ({ ...layer, ...layers[layer.name] }));
  const airBehind = [...far, ...behind, ...(first.airBehind ?? [])];

  return {
    ...scene,
    ambient: near,
    layers: [...behindAll, { ...first, airBehind }, ...rest],
    fronts: scene.fronts.map((layer) => ({ ...layer, ...layers[layer.name] })),
  };
}
