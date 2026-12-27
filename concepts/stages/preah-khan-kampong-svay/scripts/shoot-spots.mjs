// Stills of a road: along it (`screens`, `at`), down a ride, and what a frame costs at each spot.
import { run } from './shoot-chrome.mjs';
import { flag } from './shoot-options.mjs';
import { picture, save } from './shoot-save.mjs';
import { timeScript } from './shoot-time.mjs';

async function shotAt(mission, x, { ticks, clear }) {
  const state = await run(`
    const s = window.__shoot;
    s.seekAlong(s.game, s.missionAt(${mission}), ${x});
    s.ticks(${ticks}, ${clear});
    await s.draw();
    return s.state();
  `);

  return { state, data: await picture() };
}

function spotsAlong(road) {
  const step = Number(flag('step', 192));
  const only = flag('zone', null);
  const spots = [];
  for (const zone of road.zones) {
    if (only !== null && zone.i !== Number(only)) {
      continue;
    }

    for (let x = zone.start + 60; x < zone.right - 40; x += step) {
      spots.push({ zone, x: Math.round(x) });
    }
  }

  return spots;
}

export async function takeSpots(mission, spots) {
  const options = { ticks: Number(flag('ticks', 40)), clear: !flag('fight', false) };
  for (const { zone, x } of spots) {
    const { state, data } = await shotAt(mission, x, options);
    const name = `z${zone?.i ?? state.zone}-x${String(x).padStart(5, '0')}`;
    save(name, data);
    console.log(name, JSON.stringify(state));
  }
}

export const screens = (mission, road) => takeSpots(mission, spotsAlong(road));

export async function ride(mission) {
  const zone = Number(flag('zone', 0));
  for (const share of String(flag('shares', '0.05,0.25,0.5,0.75,0.95')).split(',')) {
    const state = await run(`
      const s = window.__shoot;
      s.seekRide(s.game, s.missionAt(${mission}), { zone: ${zone}, share: ${share} });
      await s.draw();
      return s.state();
    `);
    save(`ride${zone}-${share}`, await picture());
    console.log(share, JSON.stringify(state));
  }
}

// how long a frame takes to draw and a tick to run at each spot; compare it only with another mission's, timed
// in the same minute
export async function time(mission, road) {
  const frames = Number(flag('frames', 60));
  for (const { zone, x } of spotsAlong(road)) {
    const { draw, worst, tick, pictures, covered } = await run(timeScript({ mission, x, frames }));
    const [median, p95, sim] = [draw, worst, tick].map((ms) => ms.toFixed(2));
    console.log(
      `z${zone.i} x${x} draw ${median} p95 ${p95} tick ${sim} pictures ${pictures} screens ${covered.toFixed(1)}`,
    );
  }
}
