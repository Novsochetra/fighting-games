import { HEROES } from '../../data/heroes.js';
import { firstMission } from '../../data/missions/road.js';
import { endCoop, startCoop } from '../../sim/coop/partner.js';
import { resumeCheckpoint, selectMission } from '../../sim/stage/flow.js';

// Player 2 is offered a Shade other than Player 1's to begin with
export function partnerPickStart(game) {
  const taken = HEROES.findIndex((hero) => hero.id === game.settings.hero);

  return HEROES[(taken + 1) % HEROES.length].id;
}

function pickPlayerHero({ game, menus, seats }, heroId) {
  game.settings.hero = heroId;
  game.io.saveSettings(game.settings);

  if (seats.picking) {
    menus.back();
    seats.picking = 'partner';
    menus.open('heroes');
  }
}

function layRoad(game, fromSaved) {
  if (fromSaved && game.checkpoint) {
    resumeCheckpoint(game);
  } else {
    selectMission(game, firstMission());
  }
}

// every run starts the same way, a new one or a saved one, for one player or two: the players
// screen says who plays, then each picks a Shade, Player 1 first
export function createRunStart(services) {
  const { game, menus, seats } = services;
  let fromSaved = false;

  function askWhoPlays(saved) {
    fromSaved = saved;
    menus.open('players');
  }

  function startPlayers() {
    endCoop(game);
    layRoad(game, fromSaved);
    seats.picking = seats.partner ? 'player' : null;
    menus.panels.players.leave();
    menus.open('heroes');
  }

  return {
    actions: {
      play: () => askWhoPlays(false),
      continueSaved: () => game.checkpoint && askWhoPlays(true),
      shareKeys: () => seats.takePartner({ kind: 'keys' }),
      phone1: () => seats.showCode(1),
      phone2: () => seats.showCode(2),
      hideCode: () => seats.showCode(0),
      dropPlayer: () => seats.clearPlayer(),
      dropPartner: () => seats.clearPartner(),
      startPlayers,
    },

    // true once the Shades are all picked and the run may begin
    pick(heroId) {
      if (seats.picking === 'partner') {
        seats.picking = null;
        startCoop(game, heroId);
        layRoad(game, fromSaved);
      } else {
        pickPlayerHero(services, heroId);
      }

      return !seats.picking;
    },
  };
}
