import { missionAt } from '../../../src/data/missions/index.js';
import { isRiding, exitWaiting } from '../../../src/sim/stage/exits.js';
import { createMemory, drive, keepAlive } from './autopilot/drive.js';
import { standingFoes } from './autopilot/foes.js';

export function createTour() {
  return {
    autopilot: true,
    quickFights: false,
    stopAtEnd: true,
    mission: null,
    memory: createMemory(),
    stuck: [],
    ended: false,
  };
}

export function restartTour(tour, missionIndex) {
  Object.assign(tour, { mission: missionIndex, memory: createMemory(), stuck: [], ended: false });
}

function noteStuck(tour, game, x) {
  const zone = missionAt(game.missionIndex).zones[game.stage.zoneIndex];
  tour.stuck.push({ x: Math.round(x), zone: zone?.label ?? '', mission: game.missionIndex });
}

export function tourFrame(tour, game) {
  // the last mission's end is the run's: the game itself stops there, on its credits
  if (game.mode === 'clear') {
    tour.ended = tour.mission !== null;
  }

  if (tour.mission === null || game.mode !== 'play') {
    return false;
  }

  keepAlive(game);

  if (tour.stopAtEnd && game.missionIndex !== tour.mission && !tour.ended) {
    tour.ended = true;
    return true;
  }

  if (tour.autopilot) {
    const stuckAt = drive(game, tour.memory, tour);
    if (stuckAt !== null) {
      noteStuck(tour, game, stuckAt);
    }
  }

  return false;
}

function doing(game) {
  if (isRiding(game)) {
    return 'riding to the next zone';
  }

  if (exitWaiting(game)) {
    return 'walking onto the way out';
  }

  const foes = standingFoes(game).length;
  if (foes > 0) {
    return `fighting ${foes} raider${foes === 1 ? '' : 's'}`;
  }

  return 'walking';
}

export function describe(tour, game) {
  if (tour.mission === null || game.mode === 'title') {
    return 'Pick a mission and press Start.';
  }

  if (tour.ended) {
    const done = missionAt(tour.mission);

    return `${done.number} ${done.name} is over. Press Start to see it again.`;
  }

  const mission = missionAt(game.missionIndex);
  const zone = mission.zones[game.stage.zoneIndex];
  const where = `${mission.number} ${mission.name} · ${zone?.label ?? ''} · x ${Math.round(game.player.x)}`;

  return `${where} · ${doing(game)}`;
}
