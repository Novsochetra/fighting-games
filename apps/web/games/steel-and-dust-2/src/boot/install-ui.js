import { canVibrate } from '../../../../packages/input/src/rumble.js';
import { createCreditsPanel, installCreditsEnd } from '../ui/credits/credits-panel.js';
import { createSupportersFeed } from '../ui/credits/supporters-feed.js';
import { createDemoStage } from '../ui/help/demo-stage.js';
import { createHelpPanel } from '../ui/help/help-panel.js';
import { installCarouselEvents } from '../ui/heroes/carousel-events.js';
import { installPhoneSeats } from '../ui/players/phone-seats.js';
import { createPlayersPanel } from '../ui/players/players-panel.js';
import { createHeroPanel } from '../ui/heroes/hero-panel.js';
import { installBoardEvents } from '../ui/leaderboard/board-events.js';
import { createLeaderboardPanel } from '../ui/leaderboard/leaderboard-panel.js';
import { createArcadeExit } from '../../../../packages/host/src/arcade-exit.js';
import { createMenuActions } from '../ui/menus/menu-actions.js';
import { MenuController } from '../ui/menus/menu-controller.js';
import { installMenuEvents } from '../ui/menus/menu-events.js';
import { createNavigator, handleMenuKey } from '../ui/menus/menu-navigation.js';
import { installPostEvents } from '../ui/post/post-events.js';
import { createPadExits } from '../pad/pad-exits.js';
import { createJoinPanel } from '../ui/phone/join-panel.js';
import { createPhonePanel } from '../ui/phone/phone-panel.js';
import { createPostPanel } from '../ui/post/post-panel.js';
import { createFullscreen, installFullscreen } from '../ui/screen/fullscreen.js';
import {
  installGestureGuards,
  installMenuTapFix,
} from '../../../../packages/screen/src/gesture-guards.js';
import { createScreenFit, installScreenFit } from '../ui/screen/screen-fit.js';
import { installSettingsEvents } from '../ui/settings/settings-events.js';
import { createSettingsPanels } from '../ui/settings/settings-panel.js';
import { createShare } from '../ui/share/share-run.js';
import { createSkinPicker } from '../ui/skins/skin-picker.js';

function isIos(navigator) {
  return (
    /iP(hone|od|ad)/.test(navigator.platform) ||
    (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1)
  );
}

function createPanels(context) {
  const { elements, game, audio, layout, ui, window, supporters, online, seats, phones } = context;
  const { demoStage } = context;
  const panels = {
    ...createSettingsPanels({ elements, game, audio, layout, ui, canVibrate: canVibrate(window) }),
    help: createHelpPanel({
      title: elements.helpTitle,
      tabs: elements.helpTabs,
      body: elements.helpBody,
      game,
      ui,
      layout,
      demoStage,
      audio,
    }),
    heroes: createHeroPanel({ list: elements.heroList, game, seats }),
    players: createPlayersPanel({ root: elements.players, game, ui, seats, phones }),
    leaderboard: createLeaderboardPanel({
      list: elements.leaderboardList,
      game,
      online,
      isOnline: () => window.navigator.onLine !== false,
    }),
    post: createPostPanel({ root: elements.postPanel, game, online, ui }),
    credits: createCreditsPanel({ root: elements.credits, game, feed: supporters }),
  };
  panels.phone = createPhonePanel({ root: elements.phonePair, phones });
  panels.skins = createSkinPicker({ window, game, audio, layout, settings: panels.section });

  return panels;
}

function createExits(window) {
  const { location, history, document } = window;

  return {
    leaveForArcade: createArcadeExit({ location, history, referrer: document.referrer }),
    ...createPadExits(location),
  };
}

// keys, the d-pad and clicks reach the menus here
function installMenuInput({ document, elements, menus, act, ui, panels, audio }) {
  const navigate = createNavigator({ menus, audio, act });

  menus.navigate = navigate;
  menus.handleKey = (event) => handleMenuKey(event, { menus, navigate, ui });
  installMenuEvents({ document, menus, act, ui, panels, audio });
  installSettingsEvents({ elements, menus });
  installBoardEvents({ root: document.getElementById('m-leaderboard'), menus, panels });
  installPostEvents({ root: elements.postPanel, menus, act });
  installCarouselEvents({ stage: elements.heroStage, menus, audio });
  installCreditsEnd({ root: elements.credits, menus });
}

export function installUi({ window, elements, game, audio, ui, pad, online, phones, seats }) {
  const { document } = window;
  const layout = createScreenFit({ document, window, elements, game, ui });
  ui.onTouchShownChange = () => layout.applyTouchSettings();
  // first, so a resize or a fold refits the page before the Skins screen redraws over it
  installScreenFit(window, layout);
  const fullscreen = createFullscreen({ document, screen: window.screen, ui });
  const supporters = createSupportersFeed((address) => window.fetch(address));
  const demoStage = createDemoStage(game);
  const parts = { elements, game, audio, layout, ui, window, supporters, online, seats, phones };
  const panels = createPanels({ ...parts, demoStage });
  const exits = createExits(window);
  panels.join = createJoinPanel({ root: elements.joinGame, joinPad: exits.joinPad });
  const share = createShare({ window, document });
  const context = () => ({
    ui,
    fullscreen,
    online,
    share,
    isIos: isIos(window.navigator),
    padConnected: pad.connected,
  });
  const menus = new MenuController({ document, game, audio, ui, context, panels });
  panels.skins.select = (item) => menus.select(item);
  panels.help.select = (item) => menus.select(item, ui.usesButtons());
  installPhoneSeats({ phones, seats, menus });
  online.onChange = () => ['leaderboard', 'post'].forEach((id) => menus.redraw(id));
  const services = { game, audio, ui, fullscreen, menus, online, share, exits, seats };
  const act = createMenuActions({ ...services, leaveForArcade: exits.leaveForArcade });
  installMenuInput({ document, elements, menus, act, ui, panels, audio });
  installFullscreen({ window, document, fullscreen, layout });
  installGestureGuards({
    window,
    document,
    root: elements.app,
    surfaces: [elements.stage, elements.touch],
  });
  installMenuTapFix(elements.menus);

  return { layout, fullscreen, menus, act, supporters, demoStage };
}
