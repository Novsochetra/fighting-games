import { DEMO_PRESSES } from '../../data/move-demos/presses.js';
import { releaseAll } from '../input/create-input.js';
import { tick } from '../tick.js';
import { setUpDemo } from './demo-game.js';

const LEAD_IN = 40;
const REST = 75;
// a step that never comes out starts the demo over
const GIVE_UP = 240;
const TAP = 2;
// a blow that hits nothing is followed up this late, near the end of the time its string allows
const NO_HIT = 12;

const pressFor = ({ steps, waits = {} }, step) => ({
  ...DEMO_PRESSES[steps[step]],
  ...(waits[steps[step]] && { waits: waits[steps[step]] }),
});

const isRunning = ({ state }) => state === 'run';
const isAirborne = ({ state }) => state === 'air';

const HAPPENED = {
  runRight: (hero) => isRunning(hero) && hero.facing > 0,
  runLeft: (hero) => isRunning(hero) && hero.facing < 0,
  leap: isAirborne,
  jump: isAirborne,
  follow: isAirborne,
  dash: ({ state }) => state === 'dash',
  ult: ({ state }) => state === 'ult',
};

const hasHappened = (step, hero) =>
  HAPPENED[step] ? HAPPENED[step](hero) : hero.state === 'attack' && hero.move?.id === step;

// the next key waits for the blow before it to land, as a string pressed faster cuts its own hits short
const hasLanded = ({ state, hitConfirmed }) => state !== 'attack' || hitConfirmed;

const isDue = ({ step, waited, game }, { waits = 0 }) =>
  waited >= waits && (step === 0 || hasLanded(game.player) || waited > NO_HIT);

const isAtRest = ({ state }) => state === 'idle';

const FROM_THE_START = { step: 0, waited: 0, rested: 0, heldFor: 0, keptFor: 0 };

function restart(player) {
  setUpDemo(player.game, player.demo);
  releaseAll(player.game.input);
  Object.assign(player, FROM_THE_START);
  player.game.tickCount = 0;
}

function press(player, { action, with: direction, holdFor = TAP }) {
  const { input, player: hero } = player.game;
  const { held, pressed, buffer } = input;
  if (direction) {
    held[direction] = true;
  }

  const free = !buffer.action && !held[action] && hero.state !== 'charge';
  if (action && free) {
    pressed[action] = true;
    held[action] = true;
    player.heldFor = holdFor;
  }
}

function letGo(player, action) {
  if (player.heldFor > 0 && --player.heldFor === 0) {
    player.game.input.held[action] = false;
  }
}

function playStep(player) {
  const wanted = pressFor(player.demo, player.step);
  letGo(player, wanted.action);
  if (isDue(player, wanted)) {
    press(player, wanted);
  }

  player.waited++;
}

function keepHolding(player) {
  if (--player.keptFor === 0) {
    releaseAll(player.game.input);
  }
}

function advance(player) {
  const { game, demo } = player;
  if (game.tickCount < LEAD_IN) {
    return;
  }

  if (player.keptFor > 0) {
    keepHolding(player);
  } else if (player.step < demo.steps.length) {
    playStep(player);
  } else if (isAtRest(game.player)) {
    player.rested++;
  }
}

function noteStep(player) {
  const { game, demo, step } = player;
  if (step < demo.steps.length && hasHappened(demo.steps[step], game.player)) {
    const { keeps = 0 } = DEMO_PRESSES[demo.steps[step]];
    if (keeps === 0) {
      releaseAll(game.input);
    }

    Object.assign(player, { step: step + 1, waited: 0, heldFor: 0, keptFor: keeps });
  }
}

// the fight goes on open ground, and the road is drawn with all that stands on its terraces
function tickOnOpenGround(game) {
  const { terrain } = game;
  game.terrain = game.openGround;
  tick(game);
  game.terrain = terrain;
}

export function createDemoPlayer(game, demo) {
  const player = { game, demo, ...FROM_THE_START };

  return Object.assign(player, {
    tick() {
      if (player.rested > REST || player.waited > GIVE_UP) {
        restart(player);
      }

      advance(player);
      tickOnOpenGround(game);
      noteStep(player);
    },
  });
}
