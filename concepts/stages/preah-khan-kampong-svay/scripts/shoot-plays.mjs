// The game running on: a lake's boat under way (`sail`), and the autopilot at play (`play`).
import { run } from './shoot-chrome.mjs';
import { flag } from './shoot-options.mjs';
import { picture, save } from './shoot-save.mjs';

// a lake's boat: the hero stands on it from the bank, and a picture is kept at each second asked for
export async function sail(mission) {
  const zone = Number(flag('zone', 1));
  const clear = !flag('fight', false);
  const boarded = await run(`
    const s = window.__shoot;
    const road = s.missionAt(${mission});
    const from = road.zones[${zone}].left;
    const to = road.zones[${zone}].right;
    const boat = road.boats.find((one) => one.x >= from - 200 && one.x < to);
    s.seekAlong(s.game, road, boat.x - 30);
    s.game.stage.zoneIndex = ${zone};
    const sailing = s.game.boats.find((one) => !one.gone && Math.abs(one.x - boat.x) < 2);
    window.__boat = sailing;
    Object.assign(s.game.player, { x: sailing.x + sailing.width / 2, y: sailing.y, vx: 0, vy: 0, airborne: false });
    await s.draw();
    return { kind: boat.kind, x: boat.x, width: boat.width, mooring: boat.mooring };
  `);
  console.log(JSON.stringify(boarded));
  let now = 0;
  for (const second of String(flag('seconds', '0,3,6,9,12,15,18,21,24,27,30,33,36'))
    .split(',')
    .map(Number)) {
    const state = await run(`
      const s = window.__shoot;
      for (let i = 0; i < ${Math.round((second - now) * 60)}; i++) {
        s.ticks(1, ${clear});
        const hero = s.game.player;
        if (${clear} && window.__boat.x < window.__boat.mooring) {
          Object.assign(hero, { x: window.__boat.x + window.__boat.width / 2, y: window.__boat.y, vy: 0, airborne: false });
        }
      }
      await s.draw();
      return { ...s.state(), boat: Math.round(window.__boat.x) };
    `);
    now = second;
    save(`sail${zone}-${String(second).padStart(3, '0')}`, await picture());
    console.log(second, JSON.stringify(state));
  }
}

export async function play(mission, road) {
  const every = Number(flag('every', 120));
  const most = Number(flag('max', 20000));
  const from = flag('zone', null);
  const start = from === null ? null : road.zones[Number(from)].start;
  await run(`
    const s = window.__shoot;
    ${start === null ? '' : `s.seekAlong(s.game, s.missionAt(${mission}), ${start});`}
    Object.assign(s.tour, { autopilot: true, quickFights: ${Boolean(flag('quick', false))}, mission: ${mission}, ended: false });
  `);
  for (let tick = 0; tick < most; tick += every) {
    const state = await run(`
      const s = window.__shoot;
      const inFrame = document.getElementById('game').contentWindow;
      const { renderFrame } = await inFrame.eval("import('/games/steel-and-dust-2/src/render/render-frame.js')");
      // s.draw() would run the game on by a tick of its own
      const paint = () => renderFrame(s.game, inFrame.__steelAndDust.view());
      const { io } = s.game;
      s.game.io = { ...io, sfx: () => {} };
      for (let i = 0; i < ${every} && !s.tour.ended; i++) {
        s.game.tickCount++;
        s.tourFrame(s.tour, s.game);
        s.playPartner();
        s.runTick(s.game);
        // a boss's flash rests by the ticks he was drawn in: with none drawn between, he is lit in every picture
        if (i >= ${every} - 24) {
          paint();
        }
      }
      s.game.io = io;
      await s.draw();
      return { ...s.state(), ended: s.tour.ended, stuck: s.tour.stuck.length };
    `);
    save(`play-${String(tick + every).padStart(6, '0')}`, await picture());
    console.log(tick + every, JSON.stringify(state));
    if (state.ended) {
      break;
    }
  }
}
