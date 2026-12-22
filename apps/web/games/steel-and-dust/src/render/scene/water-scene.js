export function waterSceneOf({ terrain, backdrop, palette, cameraX, tick }) {
  const gully = {
    colors: palette.gully,
    ground: backdrop?.ground,
    deep: backdrop?.deep,
    cliff: backdrop?.cliff,
    picture: backdrop?.gully,
  };

  return {
    water: terrain.water,
    lake: backdrop?.lake,
    gully: backdrop?.moat === 'gully' ? gully : null,
    cameraX,
    tick,
  };
}
