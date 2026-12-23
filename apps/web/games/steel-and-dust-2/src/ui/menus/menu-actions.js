import { HEROES } from '../../data/heroes.js';
import { createRunStart } from '../players/run-start.js';
import {
  continueAs,
  cycleWeapon,
  playFromStart,
  quitToTitle,
  restartRun,
  resumePlay,
  startPlay,
} from '../../sim/stage/flow.js';

// the buttons that open a panel make their own sound
const QUIET_ACTIONS = new Set([
  'back',
  'help',
  'settings',
  'skins',
  'phone',
  'join',
  'leaderboard',
  'post',
  'credits',
  'play',
  'continue',
  'continueSaved',
  'startPlayers',
]);

// the same Shade list starts a run from the title, picks both Shades of a run for two and brings a
// fallen hero back as any Shade
function heroActions({ game }, { runStart, begin }) {
  const actions = {};
  for (const hero of HEROES) {
    actions[`hero-${hero.id}`] = () => {
      if (game.mode === 'over') {
        continueAs(game, hero.id);
      } else if (runStart.pick(hero.id)) {
        begin();
      }
    };
  }

  return actions;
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
    join: () => menus.open('join'),
    continue: () => menus.open('heroes'),
    back: () => menus.back(),
  };
}

function padActions({ game, exits }) {
  return {
    padMenu: () => (game.mode = 'padMenu'),
    padSeat: () => (game.mode = 'padSeat'),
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
  const runStart = createRunStart(services);
  const actions = {
    ...heroActions(services, { runStart, begin }),
    ...runStart.actions,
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
