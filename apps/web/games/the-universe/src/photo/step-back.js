const EYES = 1.3;
const BEHIND_THE_ASTRONAUT = 3.2;

function cameraOf({ mode, view, sail, orbit, travel, chart }) {
  switch (mode) {
    case 'ground':
      return view;
    case 'ship':
    case 'deep':
      return sail;
    case 'map':
      return chart.level === 'universe' ? chart.far : chart;
    case 'orbit':
      return travel ? null : orbit;
    default:
      return null;
  }
}

// Only `dist` moves, not where the player wants it, so the game glides back by itself after a photo.
export function createStepBack(game) {
  const camera = cameraOf(game);
  if (!camera) {
    return null;
  }

  const { dist } = camera;
  const isInEyes = game.mode === 'ground' && dist < EYES;
  const near = isInEyes ? BEHIND_THE_ASTRONAUT : dist;

  return (times) => {
    camera.dist = times > 1 ? near * times : dist;

    // the walls and cliffs let the camera out slowly, and time stands still in a photo
    if (game.mode === 'ground') {
      camera.room = camera.clear = null;
    }
  };
}
