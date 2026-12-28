import { MISSIONS, missionAt } from '../../../src/data/missions/index.js';
import { backdropFor } from '../../../src/render/scene/backdrop.js';
import { sceneLoaded } from '../../../src/render/scene-loaded.js';
import { startMission } from '../../tour/src/start-mission.js';
import { bareLooks } from './bare-looks.js';
import { fixRandom } from './fixed-moment.js';

const HERO = 'moss';
const LOOK_MS = 50;
const LONGEST_WAIT_MS = 120_000;

async function until(isDone, what) {
  const from = performance.now();
  while (!isDone()) {
    if (performance.now() - from > LONGEST_WAIT_MS) {
      throw new Error(`Waited too long for ${what}.`);
    }

    await new Promise((resolve) => setTimeout(resolve, LOOK_MS));
  }
}

function indexOf(theme) {
  const index = MISSIONS.findIndex((mission) => mission.theme === theme);
  if (index < 0) {
    const themes = MISSIONS.map((mission) => mission.theme).join(', ');
    throw new Error(`There is no mission "${theme}". The missions: ${themes}.`);
  }

  return index;
}

// the game's own loop ends here: how many ticks it runs before the road is in depends on how fast the
// pictures load, and two scans must come out the same
export async function openRoad({ handle, win }, { scene, hero = HERO }) {
  const { game } = handle;
  const index = indexOf(scene);
  win.requestAnimationFrame = () => 0;
  fixRandom(win);
  fixRandom(window);

  startMission(handle, index, hero);
  const view = handle.view();
  await until(() => sceneLoaded(view, game), 'the pictures of the road');

  const mission = missionAt(index);
  const backdrop = backdropFor(view, mission.theme);

  return { game, view, mission, backdrop, looks: bareLooks({ mission, backdrop }) };
}
