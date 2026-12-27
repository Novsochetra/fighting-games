import { run, send } from './shoot-chrome.mjs';
import { flag } from './shoot-options.mjs';
import { SETUP } from './shoot-page.mjs';

const port = flag('port', '9065');

export async function begin(mission) {
  await send('Runtime.enable');
  await send('Network.enable');
  await send('Page.enable');
  await send('Page.navigate', { url: `http://localhost:${port}/games/steel-and-dust-2/dev/tour/` });
  await new Promise((resolve) => setTimeout(resolve, 1500));
  await run(SETUP);

  return run(`
    const s = window.__shoot;
    const pick = document.querySelector('select[name=mission], [data-tour=mission]') ;
    const handle = document.getElementById('game').contentWindow.__steelAndDust;
    const { startMission } = await import('/games/steel-and-dust-2/dev/tour/src/start-mission.js');
    const { restartTour } = await import('/games/steel-and-dust-2/dev/tour/src/tour.js');
    restartTour(s.tour, ${mission});
    startMission(handle, ${mission}, '${flag('hero', 'moss')}');
    s.tour.autopilot = false;
    s.time.paused = false;
    await s.until(() => s.game.mode === 'play');
    if (${JSON.stringify(flag('partner', null))}) {
      const { startCoop } = await import('/games/steel-and-dust-2/src/sim/coop/partner.js');
      const { selectMission, startPlay } = await import('/games/steel-and-dust-2/src/sim/stage/flow.js');
      startCoop(s.game, ${JSON.stringify(flag('partner', null))});
      selectMission(s.game, ${mission});
      startPlay(s.game);
    }

    const view = handle.view;
    // on a busy machine the pictures and the opening wipe take far longer than a second
    const { sceneLoaded } = await import('/games/steel-and-dust-2/src/render/scene-loaded.js');
    await s.until(() => view() && sceneLoaded(view(), s.game) && s.game.fadeIn <= 0, 240000);
    s.time.paused = true;
    const mission = s.missionAt(${mission});
    return { name: mission.name, length: mission.length,
      zones: mission.zones.map((zone, i) => ({ i, label: zone.label, left: zone.left, right: zone.right, start: s.zoneStartX(mission, i), exit: zone.exit?.kind ?? null })) };
  `);
}
