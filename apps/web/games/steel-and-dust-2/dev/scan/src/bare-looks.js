const NO_AIR = { ambient: [], whileLit: null, phaseTwo: null, afterBoss: null };

function withoutAir(zoneScenes) {
  if (!zoneScenes) {
    return zoneScenes;
  }

  const byName = Object.entries(zoneScenes.byName).map(([name, scene]) => [
    name,
    { ...scene, ...NO_AIR },
  ]);

  return { ...zoneScenes, halo: null, byName: Object.fromEntries(byName) };
}

const unlit = ({ lights: _, ...zone }) => zone;

const groundOnly = (zone) => ({
  ...unlit(zone),
  ...(zone.tiles && { tiles: { ...zone.tiles, backs: [], dress: [] } }),
});

const withZones = (mission, change) => ({ ...mission, zones: mission.zones.map(change) });

const withOwnRoad = (tiles, bare = {}) => tiles && { ...tiles, ...bare, laid: new Map() };

// the road with less on it, for the `plain` and the `ground` pictures; made once a scan, as the
// renderer knows what it has laid by these very objects. Each look lays a road of its own: one laid
// for another look lets the first one's go, and the lamps' light is still cut to that
export function bareLooks({ mission, backdrop }) {
  const zoneScenes = withoutAir(backdrop.zoneScenes);
  const bare = { ...backdrop, ambient: [], zoneScenes, eclipse: null };
  const plain = { ...bare, tiles: withOwnRoad(backdrop.tiles) };
  const tiles = withOwnRoad(backdrop.tiles, { dress: {}, decks: {} });

  return {
    plain: { mission: withZones(mission, unlit), backdrop: plain },
    ground: { mission: withZones(mission, groundOnly), backdrop: { ...bare, tiles } },
  };
}

const EMPTY = [
  'fighters',
  'particles',
  'effects',
  'floaters',
  'projectiles',
  'shockwaves',
  'summons',
  'pickups',
];

export const bareGame = (game) => ({
  ...game,
  ...Object.fromEntries(EMPTY.map((list) => [list, []])),
});
