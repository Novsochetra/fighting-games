import { VIEW_WIDTH } from '../../../../src/config.js';
import { missionAt } from '../../../../src/data/missions/index.js';
import { missionWipe } from '../../../../src/render/overlays/wipe-timing.js';
import { exitWaiting, isRiding } from '../../../../src/sim/stage/exits.js';
import { isFightOver } from '../../../../src/sim/stage/loot-time.js';
import { laySlice, sliceOf, stripFor } from './film-strip.js';
import { installScrub } from './scrub.js';
import { findTimeline, layOut, markStuck, movePlayhead, setZoom } from './timeline.js';

function showsRoad(game) {
  return game.mode === 'play' && !isRiding(game) && !missionWipe(game) && !isFightOver(game);
}

export function wireTimeline({ doc, game, frame, tour, seek }) {
  const timeline = findTimeline(doc);
  const strips = new Map();
  const shown = { mission: -1, tick: -1, stuck: -1 };

  function showMission(index) {
    const mission = missionAt(index);
    layOut(timeline, mission, stripFor(strips, doc, index, mission));
    Object.assign(shown, { mission: index, stuck: -1 });
  }

  function keepStrip() {
    if (game.tickCount !== shown.tick && showsRoad(game)) {
      const cameraX = Math.round(game.camera.x);
      // a cleared zone's last screen, held for its lift, is the end of that stretch of road
      const roadEnd = exitWaiting(game) ? cameraX + VIEW_WIDTH : missionAt(shown.mission).length;
      const road = { roadFrom: game.stage.roadFrom ?? 0, length: roadEnd };
      laySlice(strips.get(shown.mission), frame, { cameraX, ...sliceOf(cameraX, road) });
    }

    shown.tick = game.tickCount;
  }

  function onFrame() {
    if (tour.mission === null || game.mode === 'title') {
      return;
    }

    if (game.missionIndex !== shown.mission) {
      showMission(game.missionIndex);
    }

    keepStrip();

    const zone = missionAt(game.missionIndex).zones[game.stage.zoneIndex];
    movePlayhead(timeline, game.player.x, `${zone?.label ?? ''} · x ${Math.round(game.player.x)}`);

    if (tour.stuck.length !== shown.stuck) {
      markStuck(
        timeline,
        tour.stuck.filter((spot) => spot.mission === shown.mission),
      );
      shown.stuck = tour.stuck.length;
    }
  }

  installScrub(timeline, seek);
  timeline.zoom.addEventListener('change', () => setZoom(timeline, Number(timeline.zoom.value)));

  return { onFrame };
}
