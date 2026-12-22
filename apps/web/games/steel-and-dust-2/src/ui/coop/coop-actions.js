import { HEROES } from '../../data/heroes.js';
import { firstMission } from '../../data/missions/road.js';
import { endCoop, startCoop } from '../../sim/coop/partner.js';
import { selectMission } from '../../sim/stage/flow.js';

// a run for two: Player 2 joins first, with START on a pad or a phone pad or by taking the arrow
// keys, then each player picks a Shade, Player 1 first
export function coopActions({ game, menus, seat }) {
  // Player 2 may have joined from the phone panel opened over the Player 2 panel: both close
  const pickHeroes = () => {
    startCoop(game, null);
    seat.picking = 'player';
    while (menus.top() !== 'title' && menus.state.stack.length > 1) {
      menus.back();
    }

    menus.open('heroes');
  };

  return {
    twoPlayers() {
      seat.wait(pickHeroes);
      menus.open('join');
    },

    shareKeys: () => seat.take({ kind: 'keys' }),
  };
}

export function playAlone(game, seat) {
  endCoop(game);
  seat.leave();
}

// Player 2 is offered a Shade other than Player 1's to begin with
export function partnerPickStart(game) {
  const taken = HEROES.findIndex((hero) => hero.id === game.settings.hero);

  return HEROES[(taken + 1) % HEROES.length].id;
}

// the hero list picks Player 1's Shade, then Player 2's, and the run starts with both on its road
export function pickCoopHero(game, { menus, seat, begin }, heroId) {
  if (seat.picking === 'player') {
    game.settings.hero = heroId;
    game.io.saveSettings(game.settings);
    seat.picking = 'partner';
    menus.back();
    menus.open('heroes');
    return;
  }

  seat.picking = null;
  startCoop(game, heroId);
  selectMission(game, firstMission());
  begin();
}
