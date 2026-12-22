// what shots.mjs runs inside the game's page. Each function is sent there as its own text, so it may
// use only its arguments, the page's globals and the others here

// runs before the page's own scripts: once `held`, the game's frame loop goes on only when pumped
export function holdFrames() {
  const hold = { held: false, queue: [], now: 0 };
  const request = globalThis.requestAnimationFrame.bind(globalThis);
  globalThis.requestAnimationFrame = (call) => (hold.held ? hold.queue.push(call) : request(call));
  globalThis.shots = { hold };
}

export async function loadShots({ modules, mission, hero }) {
  const { missions, game } = globalThis.__steelAndDust;
  const road = missions.find((one) => one.theme === mission) ?? missions[Number(mission) - 1];
  const loaded = modules.map((file) => import(file));
  Object.assign(globalThis.shots, ...(await Promise.all(loaded)), { game, road });
  globalThis.shots.startMission(globalThis.__steelAndDust, road.index, hero);

  // a zone's lift or fall is laid along the 300 px of road after it, as on the tour's timeline
  return road.zones.map(({ left, right, exit }) => right - left + (exit ? 300 : 0));
}

// without `foes` the zone's raiders are let go of and its waves held, so the road stays as it is
export function pump(zone, ticks, foes) {
  const { game, hold, road } = globalThis.shots;
  const { left, right } = road.zones[zone];
  for (let i = 0, end = game.tickCount + ticks; i < ticks * 3 && game.tickCount < end; i++) {
    game.player.hp = game.player.maxHp;
    if (!foes && !game.stage.exit) {
      game.fighters = game.fighters.filter((fighter) => fighter.side === 'player');
      Object.assign(game, { arena: { left, right }, banner: null });
      Object.assign(game.stage, { spawnQueue: [], waveDelay: 0 });
    }

    hold.now += 1000 / 60;
    hold.queue.splice(0).forEach((call) => call(hold.now));
  }
}

// each shot starts the road afresh on the same random numbers, so two runs draw the same frames
export function pose({ zone, x, ticks }, foes) {
  const { game, road, selectMission, startPlay, seekAlong } = globalThis.shots;
  let seed = 1;
  Math.random = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  selectMission(game, road.index);
  startPlay(game);
  seekAlong(game, road, road.zones[zone].left + x);
  Object.assign(game, { fadeIn: 0, banner: null, tickCount: 0 });
  pump(zone, ticks, foes);

  return [game.camera.x, game.player.x, game.player.y].map(Math.round).join(', ');
}

export function picture(scale) {
  const canvas = globalThis.document.getElementById('game');
  const size = { width: canvas.width * scale, height: canvas.height * scale };
  const copy = Object.assign(canvas.cloneNode(), size);
  const context = Object.assign(copy.getContext('2d'), { imageSmoothingEnabled: false });
  context.drawImage(canvas, 0, 0, size.width, size.height);

  return copy.toDataURL('image/png').split(',')[1];
}
