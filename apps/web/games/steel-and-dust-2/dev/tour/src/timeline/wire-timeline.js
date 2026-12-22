import { missionAt } from '../../../../src/data/missions/index.js';
import { missionWipe } from '../../../../src/render/overlays/wipe-timing.js';
import { isFightOver } from '../../../../src/sim/stage/loot-time.js';
import { laySlice, stripFor } from './film-strip.js';
import { shownX } from './ride-preview.js';
import { sliceShown, whereShown } from './shown.js';
import { installScrub } from './scrub.js';
import { findTimeline, layOut, markStuck, movePlayhead, setZoom } from './timeline.js';

function showsRoad(game) {
  return game.mode === 'play' && !missionWipe(game) && !isFightOver(game);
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
      laySlice(strips.get(shown.mission), frame, sliceShown(game, missionAt(shown.mission)));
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

    const mission = missionAt(game.missionIndex);
    movePlayhead(timeline, shownX(game, mission), whereShown(game, mission));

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
