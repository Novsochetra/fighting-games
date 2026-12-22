import { HEROES } from '../../data/heroes.js';
import { firstMission } from '../../data/missions/road.js';
import { coopActions, pickCoopHero, playAlone } from '../coop/coop-actions.js';
import {
  continueAs,
  cycleWeapon,
  playFromStart,
  quitToTitle,
  restartRun,
  resumeCheckpoint,
  resumePlay,
  selectMission,
  startPlay,
} from '../../sim/stage/flow.js';

// the buttons that open a panel make their own sound
const QUIET_ACTIONS = new Set([
  'back',
  'help',
  'settings',
  'skins',
  'phone',
  'leaderboard',
  'post',
  'credits',
  'play',
  'continue',
  'continueSaved',
  'twoPlayers',
]);

// the same Shade list starts a run from the title, picks both Shades of a run for two and brings a
// fallen hero back as any Shade
function heroActions({ game, menus, seat }, begin) {
  const actions = {};
  for (const hero of HEROES) {
    actions[`hero-${hero.id}`] = () => {
      if (game.mode === 'over') {
        continueAs(game, hero.id);
        return;
      }

      if (seat.picking) {
        pickCoopHero(game, { menus, seat, begin }, hero.id);
        return;
      }

      game.settings.hero = hero.id;
      game.io.saveSettings(game.settings);
      begin();
    };
  }

  return actions;
}

// a new run starts at the first mission and a saved one where it was saved: its road is set up
// behind the menu, then the Shade is chosen
function playAction({ game, menus, seat }) {
  return () => {
    playAlone(game, seat);
    selectMission(game, firstMission());
    menus.open('heroes');
  };
}

function continueSavedAction({ game, menus, seat }) {
  return () => {
    if (game.checkpoint) {
      playAlone(game, seat);
      resumeCheckpoint(game);
      menus.open('heroes');
    }
  };
}

// the board opens on the tab the run that just ended is on; posting opens with the name last used
function onlineActions({ game, menus, online, share }) {
  return {
    leaderboard() {
      menus.panels.leaderboard.chooseTab();
      menus.open('leaderboard');
    },

    post() {
      menus.panels.post.reset();
      menus.open('post');
    },

    sendScore: () => online.post(game.lastRun, menus.panels.post.state.name),
    share: () => share(game.lastRun, online.rankOf(game.lastRun)),
  };
}

// the buttons that open a panel over the menu, or close the one on top
function panelActions(menus) {
  return {
    credits: () => menus.open('credits'),
    help: () => menus.open('help'),
    settings: () => menus.open('settings'),
    skins: () => menus.open('skins'),
    phone: () => menus.open('phone'),
    continue: () => menus.open('heroes'),
    back: () => menus.back(),
  };
}

function padActions({ game, exits }) {
  return {
    padMenu: () => (game.mode = 'padMenu'),
    padResume: () => (game.mode = 'pad'),
    // the page's address still holds the room's code, so a reload joins the same room
    padAgain: () => exits.reload(),
    padLeave: () => exits.leavePad(),
  };
}

export function createMenuActions(services) {
  const { game, audio, ui, fullscreen, menus, leaveForArcade } = services;
  const begin = () => {
    if (ui.isTouchOn() && fullscreen.supported && !fullscreen.isActive()) {
      fullscreen.enter();
    }

    startPlay(game);
    menus.forgetMode();
  };
  const actions = {
    ...heroActions(services, begin),
    play: playAction(services),
    continueSaved: continueSavedAction(services),
    ...coopActions(services),
    ...onlineActions(services),
    ...panelActions(menus),
    again: () => playFromStart(game),
    resume: () => resumePlay(game),
    fullscreen: () => fullscreen.toggle(),
    restart: () => restartRun(game),
    quit: () => quitToTitle(game),

    weapon() {
      cycleWeapon(game);
      menus.refresh();
    },

    arcade: leaveForArcade,
    ...padActions(services),
  };

  return function act(name) {
    const action = actions[name];
    if (!action) {
      return;
    }

    if (!QUIET_ACTIONS.has(name)) {
      audio.sfx('uiOk');
    }

    action();
  };
}
