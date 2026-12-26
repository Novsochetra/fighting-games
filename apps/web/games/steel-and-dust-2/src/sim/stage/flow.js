import { COLORS } from '../../art/colors.js';
import { HERO_THEMES } from '../../art/hero-themes.js';
import { heroById } from '../../data/heroes.js';
import { firstMission, missionPlace, nextMission } from '../../data/missions/road.js';
import { WEAPON_IDS, WEAPONS } from '../../data/weapons/index.js';
import { holdsOwnWeapon, setWeapon, takeOwnWeapon, takesWeapons } from '../fighters/loadout.js';
import { placeOnGround } from '../fighters/terrain-motion.js';
import { addFloatText, showBanner } from '../fx/effects.js';
import { refreshPose } from '../pose/refresh-pose.js';
import { resetRun } from '../reset-run.js';
import { saveCheckpoint } from './checkpoint.js';
import { hasLivesLeft } from './lives.js';
import { missionOf } from './mission.js';
import { REVEAL_FRAMES } from './stage-clear.js';
import { startWayIn } from './way-in.js';
import { reviveHero } from './revive.js';
import { heroesOf } from '../coop/heroes.js';

function announceMission(game) {
  const mission = missionOf(game);
  game.fadeIn = REVEAL_FRAMES;
  showBanner(game, {
    text: `Mission ${missionPlace(game.missionIndex)}`,
    sub: mission.name,
    color: COLORS.amber,
    time: 140,
    stamp: true,
  });
  game.io.sfx('reveal');
  saveCheckpoint(game);
}

// the road is set up before the hero is picked, so the hero takes up its own weapon only now; a
// run for one that starts from nothing asks for its ticket to the online board, which a saved run has
export function startPlay(game) {
  for (const hero of heroesOf(game)) {
    takeOwnWeapon(game, hero);
  }

  game.mode = 'play';
  game.hint = null;

  if (game.playTime === 0 && !game.settings.training && !game.coop) {
    game.io.runStarted();
  }

  announceMission(game);
}

// the score, the purse, the clock, the continues, the lives and the ULT bar carry over; the hero
// starts fresh, coming out of the new road's way in
export function enterNextMission(game) {
  const { score, coins, playTime, continues, lives, ultMeter } = game;
  resetRun(game, nextMission(game.missionIndex));
  Object.assign(game, { score, coins, playTime, continues, lives, ultMeter });
  startWayIn(game);
  announceMission(game);
}

export function resumePlay(game) {
  game.mode = 'play';
}

export function pause(game) {
  if (game.mode === 'play') {
    game.mode = 'pause';
  }
}

export function restartRun(game) {
  const { lives } = game;
  resetRun(game, game.missionIndex);
  game.lives = lives;
  startPlay(game);
}

export function playFromStart(game) {
  resetRun(game, firstMission());
  startPlay(game);
}

export function placeOnTitle(game) {
  game.player.x = 90;
  placeOnGround(game.terrain, game.player);
  game.camera.x = 0;
  refreshPose(game.player);
}

export function selectMission(game, index) {
  resetRun(game, index);
  placeOnTitle(game);
}

// a saved run picks up at the start of the mission it was on, with what it carried into it
export function resumeCheckpoint(game) {
  const { mission, score, coins, playTime, continues, lives, ultMeter } = game.checkpoint;
  selectMission(game, mission);
  Object.assign(game, { score, coins, playTime, continues, lives, ultMeter });
}

export function quitToTitle(game) {
  selectMission(game, firstMission());
  game.mode = 'title';
}

export function continueRun(game) {
  if (!hasLivesLeft(game)) {
    return;
  }

  game.continues++;
  game.mode = 'play';
  reviveHero(game, game.player);
}

// a fallen hero may come back as another Shade: the run, a weapon picked up and the ULT bar stay,
// and a hero who held only their own weapon, or comes back bare-handed, has the new one's
export function continueAs(game, heroId) {
  if (!hasLivesLeft(game)) {
    return;
  }

  const hero = heroById(heroId);
  game.settings.hero = hero.id;
  game.io.saveSettings(game.settings);
  const { player } = game;
  if (holdsOwnWeapon(player) || !takesWeapons(game, player)) {
    takeOwnWeapon(game, player);
  }

  continueRun(game);
  addFloatText(game, {
    x: player.x,
    y: player.y - 52,
    text: hero.name,
    color: HERO_THEMES[hero.id].spark,
  });
}

export function equipWeapon(game, id) {
  const player = game.player;
  if (!takesWeapons(game, player)) {
    return;
  }

  setWeapon(game, player, id);
  addFloatText(game, {
    x: player.x,
    y: player.y - 48,
    text: WEAPONS[id].name,
    color: WEAPONS[id].trailColor,
  });
  game.io.sfx('pickup');
  game.weaponPopup = 50;
  game.durabilityWarned = false;
}

export function cycleWeapon(game) {
  const next = WEAPON_IDS[(WEAPON_IDS.indexOf(game.player.weapon.id) + 1) % WEAPON_IDS.length];
  equipWeapon(game, next);
}
