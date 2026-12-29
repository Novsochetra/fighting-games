import { gridOf } from './26-phnom-banan-grid.js';
import { TOWERS_FIRES, TOWERS_STREAM } from './26-phnom-banan-stream.js';
import { cover } from './26-phnom-banan-tells.js';
import { TOWERS_DRESS } from './26-phnom-banan-towers-dress.js';

const { at, floors } = gridOf(8);

const LANDING = 32;
const COURT = 16;
const STEP = 8;

// a stub of the old gallery, as tall as its picture
const stub = (from, foot, kind) => ({ at: from, width: 32, top: foot + 48, kind });

export const FIVE_TOWERS = {
  boss: 'warden',
  label: 'The Five Towers',
  scene: 'towers',
  tiles: 'pb-summit',
  ambience: { wind: 0.3 },
  // the landing over the hoist's well, the sunken court before the great tower, the gate's own floor
  ground: floors({ from: LANDING, to: 384 }, [
    [7, LANDING - STEP],
    [8, COURT],
    [15, COURT + STEP],
    [16, LANDING],
  ]),
  // each stub between two towers, with a low block at its foot
  platforms: [stub(at(1) + 4, LANDING, 'pbStubTower32'), stub(at(13) + 4, COURT, 'pbStubBroken32')],
  covers: [cover(at(3) - 2, 'towerCornice'), cover(at(14), 'towerLaterite')],
  batStream: TOWERS_STREAM,
  fires: TOWERS_FIRES,
  dress: TOWERS_DRESS,
};
