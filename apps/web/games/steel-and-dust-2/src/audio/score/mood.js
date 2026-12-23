import { missionAt } from '../../data/missions/index.js';
import { bossTurned } from '../../sim/brains/enemy/boss-kit.js';
import { heroesOf } from '../../sim/coop/heroes.js';
import { zonesHeard } from '../live/weather/levels.js';
import { raidersUp } from '../raiders-up.js';

const CALM = 0;
const FIGHT = 1;
const FIERCE = 2;
const HOT_COMBO = 10;
const NEAR_END = 0.28;

const bossMet = ({ boss }) => Boolean(boss) && !boss.entering && boss.state !== 'ko';

function sectionOf(game) {
  if (game.lootTime) {
    return 'peace';
  }

  if (bossMet(game)) {
    return 'boss';
  }

  const { zones } = missionAt(game.missionIndex);
  const zone = zones[game.stage.zoneIndex];
  // the walk to a boss is short, so his ground is heard from the last fight before it on
  if (zone.boss) {
    return zone.scene;
  }

  const { from, to, share } = zonesHeard(game, zones);

  return (share < 0.5 ? from : to).scene;
}

function heatOf(game) {
  if (game.lootTime || game.mode === 'over') {
    return CALM;
  }

  if (bossMet(game)) {
    return bossTurned(game.boss) ? FIERCE : FIGHT;
  }

  if (!raidersUp(game)) {
    return CALM;
  }

  const { stage, combo } = game;
  const { waves } = missionAt(game.missionIndex).zones[stage.zoneIndex];
  const isLastWave = stage.waveIndex >= waves.length - 1;

  return isLastWave || combo.count >= HOT_COMBO ? FIERCE : FIGHT;
}

const isNearEnd = (game) =>
  heroesOf(game).some(({ hp, maxHp }) => hp > 0 && hp <= maxHp * NEAR_END);

function toneOf(game) {
  if (game.mode !== 'play') {
    return 'away';
  }

  if (game.ultFreeze > 0) {
    return 'ultimate';
  }

  return isNearEnd(game) && !game.lootTime ? 'danger' : 'clear';
}

export function moodOf(game) {
  return { section: sectionOf(game), heat: heatOf(game), tone: toneOf(game) };
}
