/* global Image, document, window */
import {
  drive,
  createMemory,
} from '../../../../apps/web/games/steel-and-dust-2/dev/tour/src/autopilot/drive.js';
import { PAINTED_BACKDROPS } from '../../../../apps/web/games/steel-and-dust-2/src/data/backdrops/index.js';
import { MISSIONS } from '../../../../apps/web/games/steel-and-dust-2/src/data/missions/index.js';
import { layoutMission } from '../../../../apps/web/games/steel-and-dust-2/src/data/missions/layout.js';
import { createView } from '../../../../apps/web/games/steel-and-dust-2/src/render/create-view.js';
import { renderFrame } from '../../../../apps/web/games/steel-and-dust-2/src/render/render-frame.js';
import { sceneLoaded } from '../../../../apps/web/games/steel-and-dust-2/src/render/scene-loaded.js';
import { knockOut } from '../../../../apps/web/games/steel-and-dust-2/src/sim/combat/knock-out.js';
import {
  RIDE_SPEC,
  keepAlive,
  raidersOf,
  rideGame,
} from '../../../../apps/web/games/steel-and-dust-2/test/support/baray-ride.js';

const KITS = ['pk-road', 'pk-bed', 'pk-wall', 'pk-gallery', 'pk-court'];
const BED = [[120, 1448, 8, -40]];

function layRoad() {
  const zones = RIDE_SPEC.zones.map((zone, index) => ({
    ...zone,
    tiles: KITS[index],
    ...(zone.dry && {
      blocks: BED,
      materials: [
        [-300, 120, 'pk-road'],
        [1448, 1686, 'pk-wall'],
      ],
    }),
  }));
  MISSIONS.push(layoutMission({ ...RIDE_SPEC, zones }, MISSIONS.length));
  PAINTED_BACKDROPS.banteaySrei = {
    folder: 'preah-khan',
    crossSection: false,
    layers: [{ name: 'look-sky', parallax: 0.03 }],
    lake: true,
    lakeLife: { egret: null, fish: null, roams: false },
    ambient: [],
    tileKits: KITS.map((name) => ({ name, autotile: true, strip: true, fringe: true, mat: true })),
  };
}

let run = null;

function createCanvas(width, height) {
  return Object.assign(document.createElement('canvas'), { width, height });
}

window.startRide = async ({ zone, coop, beat, walk, base }) => {
  layRoad();
  const { game, boat } = rideGame(Number(zone), { coop });
  const screen = createCanvas(768, 432);
  const view = createView({
    context: screen.getContext('2d'),
    createCanvas,
    createImage: () => new Image(),
    baseUrl: base,
  });
  run = { game, boat, view, screen, beat: Number(beat), walk, tick: 0, memory: createMemory() };
  for (let i = 0; i < 400 && !sceneLoaded(view, game); i++) {
    await new Promise((done) => setTimeout(done, 50));
  }

  await new Promise((done) => setTimeout(done, 400));
  // the diamonds that open a mission go by drawn frames, not by ticks
  for (let i = 0; i < 120; i++) {
    renderFrame(game, view);
  }
};

function step({ game, beat, memory, walk }) {
  if (walk) {
    game.input.held.right = true;
  } else {
    drive(game, memory, { quickFights: false });
  }

  for (const raider of raidersOf(game).filter((one) => !one.aboard)) {
    raider.landed = (raider.landed ?? 0) + 1;
    if (raider.landed > beat) {
      knockOut(game, raider, 1);
    }
  }
}

window.rideShot = async (tick) => {
  const { game, boat, view, screen } = run;
  keepAlive(game, tick - run.tick, () => step(run));
  run.tick = tick;
  renderFrame(game, view);
  await new Promise((done) => setTimeout(done, 60));
  renderFrame(game, view);
  const said = `deck ${boat.x} hero ${Math.round(game.player.x - boat.x)},${game.player.y} zone ${game.stage.zoneIndex}/${game.stage.waveIndex} ${game.boats.filter((one) => one.raiders).map((one) => one.state)}`;

  return { picture: screen.toDataURL('image/png').split(',')[1], said };
};
