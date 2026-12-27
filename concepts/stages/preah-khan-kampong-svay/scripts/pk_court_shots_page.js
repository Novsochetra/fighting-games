// The tools pk_court_shots.mjs lays on the page's `window.__court`: `SETUP` is a function's text, run there.
/* global window, document, court */
import { SCENE_PARTS } from './pk_court_shots_scenes.js';

// each function below is sent to the page as its text, so it knows only the others and `court`
async function until(test, ms = 240000) {
  const end = Date.now() + ms;
  while (!test()) {
    if (Date.now() > end) {
      throw new Error(`waited too long for ${test}`);
    }

    await new Promise((done) => setTimeout(done, 100));
  }
}

async function loadGame() {
  const load = (path) => import(`/games/steel-and-dust-2/${path}`);
  const parts = await Promise.all([
    load('src/data/missions/index.js'),
    load('dev/tour/src/timeline/ride-preview.js'),
    load('dev/tour/src/start-mission.js'),
    load('dev/tour/src/tour.js'),
    load('src/sim/tick.js'),
    load('src/sim/fighters/actions.js'),
    load('src/sim/combat/knock-out.js'),
    load('src/render/scene-loaded.js'),
  ]);

  return Object.assign({}, ...parts);
}

async function openRoad(hero) {
  await until(() => window.__tour);
  const tools = await loadGame();
  const index = tools.MISSIONS.findIndex((one) => one.theme === 'preahKhan');
  const road = tools.MISSIONS[index];
  const { tour, time, game } = window.__tour;
  const page = document.getElementById('game');
  const handle = page.contentWindow.__steelAndDust;

  tools.restartTour(tour, index);
  tools.startMission(handle, index, hero);
  tour.autopilot = false;
  time.paused = false;
  await until(() => game.mode === 'play');
  await until(() => handle.view() && tools.sceneLoaded(handle.view(), game) && game.fadeIn <= 0);
  time.paused = true;

  return { ...tools, road, time, game, page, left: road.zones.at(-1).left };
}

async function pictureNow() {
  const { page, time } = court;
  time.steps = 1;
  for (let i = 0; i < 3; i++) {
    await new Promise((done) => page.contentWindow.requestAnimationFrame(done));
  }

  const inside = page.contentDocument;

  return (inside.querySelector('canvas#game') ?? inside.querySelector('canvas')).toDataURL();
}

function play(count, watch = () => {}) {
  const { game } = court;
  const { io } = game;
  game.io = { ...io, sfx: () => {} };
  for (let i = 0; i < count; i++) {
    game.tickCount++;
    court.runTick(game);
    watch();
  }

  game.io = io;
}

function stateNow() {
  const { game, left } = court;
  const { boss: krut, player, camera } = game;
  const at = (x) => Math.round(x - left);

  return {
    ...{ camera: at(camera.x), hero: at(player.x), fighters: game.fighters.length },
    ...(krut && { krut: at(krut.x), rise: Math.round(184 - krut.y), move: krut.move?.id }),
    ...(krut?.yielding && { phase: krut.yielding.phase }),
  };
}

async function keep(label) {
  return {
    ...{ label: String(label).padStart(3, '0') },
    ...{ picture: await pictureNow(), state: stateNow() },
  };
}

async function along(ticks, watch) {
  const kept = [];
  let now = 0;
  for (const tick of ticks) {
    play(tick - now, watch);
    now = tick;
    kept.push(await keep(tick));
  }

  return kept;
}

function goTo(offset) {
  court.seekAlong(court.game, court.road, court.left + offset);
}

// the hero is not hurt, and Krut has nothing on his mind but what he is told
function hold() {
  const { player, boss } = court.game;
  Object.assign(player, { invincible: 9, hp: player.maxHp });
  if (boss) {
    boss.ai.cooldown = 9999;
  }
}

const TOOLS = [until, loadGame, openRoad, pictureNow, play, stateNow, keep, along, goTo, hold];

export const SETUP = `async (hero) => {
  let court = null;
  ${[...TOOLS, ...SCENE_PARTS].join('\n')}
  court = await openRoad(hero);
  window.__court = { ...court, playScene };
}`;
