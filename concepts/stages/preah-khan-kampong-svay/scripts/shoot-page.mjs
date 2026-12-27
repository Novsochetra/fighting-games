// What `shoot.mjs` runs in the map tour's page before anything else: the game's own modules and the few steps
// every mode takes (`window.__shoot`).
export const SETUP = `
  const until = async (test, ms = 60000) => {
    const end = performance.now() + ms;
    while (!test()) {
      if (performance.now() > end) throw new Error('waited too long for ' + test + ' at tick ' + window.__tour?.game.tickCount);
      await new Promise((done) => setTimeout(done, 100));
    }
  };
  await until(() => window.__tour);
  const base = '/games/steel-and-dust-2/';
  const { seekAlong, seekRide } = await import(base + 'dev/tour/src/timeline/ride-preview.js');
  const { zoneStartX } = await import(base + 'dev/tour/src/timeline/road.js');
  const { knockOutFoes } = await import(base + 'dev/tour/src/autopilot/foes.js');
  const { tourFrame } = await import(base + 'dev/tour/src/tour.js');
  const { runTick } = await import(base + 'src/sim/tick.js');
  const { missionAt } = await import(base + 'src/data/missions/index.js');
  const { isRiding } = await import(base + 'src/sim/stage/exits.js');
  const { tour, time, game } = window.__tour;
  const frame = document.getElementById('game');
  const canvas = frame.contentDocument.querySelector('canvas#game') ?? frame.contentDocument.querySelector('canvas');
  const nextFrame = () => new Promise((done) => frame.contentWindow.requestAnimationFrame(() => done()));
  const draw = async () => { time.steps = 1; await nextFrame(); await nextFrame(); await nextFrame(); };
  const ticks = (count, clear) => {
    const { io } = game;
    game.io = { ...io, sfx: () => {} };
    for (let i = 0; i < count; i++) { game.tickCount++; runTick(game); if (clear) clearFoes(); }
    game.io = io;
  };
  const clearFoes = () => {
    game.fighters = game.fighters.filter((one) => one.side !== 'enemy');
    if (game.stage.spawnQueue) game.stage.spawnQueue = [];
  };
  const { steer } = await import(base + 'dev/tour/src/autopilot/steer.js');
  const { createMemory } = await import(base + 'dev/tour/src/autopilot/drive.js');
  const partnerMemory = { ...createMemory(), x: 0 };
  // the autopilot's own steps, seen from the second hero's place and pressed on his keys
  const playPartner = () => {
    const { partner } = game;
    if (!partner || partner.away || partner.out) return;
    partnerMemory.still = Math.abs(partner.x - partnerMemory.x) < 0.2 ? partnerMemory.still + 1 : 0;
    partnerMemory.x = partner.x;
    const seen = Object.create(game, { player: { value: partner } });
    const intent = steer(seen, partnerMemory, missionAt(game.missionIndex).zones[game.stage.zoneIndex]);
    const { held, pressed } = game.coop.input;
    Object.assign(held, { right: intent.move > 0, left: intent.move < 0, jump: intent.jump || (held.jump && partner.vy < 0) });
    Object.assign(pressed, { jump: intent.jump && !partner.airborne, light: intent.light });
  };
  const state = () => ({ x: Math.round(game.player.x), y: Math.round(game.player.y), camera: Math.round(game.camera.x),
    zone: game.stage.zoneIndex, riding: isRiding(game), mode: game.mode, mission: game.missionIndex,
    foes: game.fighters.filter((one) => one.side === 'enemy').length, lives: game.lives,
    ...(game.partner && { partner: Math.round(game.partner.x), partnerY: Math.round(game.partner.y) }) });
  window.__shoot = { until, seekAlong, seekRide, zoneStartX, knockOutFoes, tourFrame, runTick, missionAt, isRiding,
    tour, time, game, canvas, nextFrame, draw, ticks, clearFoes, state, playPartner };
`;
