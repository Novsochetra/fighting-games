import { createDemoView, drawDemo } from '../../render/draw-demo.js';
import { sceneLoaded } from '../../render/scene-loaded.js';
import { createDemoGame } from '../../sim/demo/demo-game.js';
import { createDemoPlayer } from '../../sim/demo/demo-player.js';

function lightKeys(keys, step) {
  [...keys].forEach((key, i) => {
    key.classList.toggle('done', i < step);
    key.classList.toggle('now', i === step - 1);
  });
}

function playTicks({ player, keys }, count) {
  const { step } = player;
  for (let i = 0; i < count; i++) {
    player.tick();
  }

  if (player.step !== step) {
    lightKeys(keys, player.step);
  }
}

function layIn(canvas, screen) {
  if (canvas.parentNode !== screen) {
    screen.append(canvas);
  }
}

// the little screen in How to play that a hero's moves play on, in a game of their own beside the
// player's. It keeps nothing once it is cleared: its hero's strips go with it
export function createDemoStage(game) {
  let shown = null;
  let view = null;

  return {
    isOn: () => shown !== null,

    show(body, { heroId, demo }) {
      shown = {
        player: createDemoPlayer(createDemoGame(game, { heroId, demo }), demo),
        screen: body.querySelector('.demo-screen'),
        keys: body.querySelectorAll('.demo-key'),
      };
    },

    clear() {
      shown = null;
      view = null;
    },

    frame(ticks, gameView) {
      if (!shown) {
        return;
      }

      view ??= createDemoView(gameView);
      layIn(view.close.canvas, shown.screen);

      const demoGame = shown.player.game;
      if (sceneLoaded(view, demoGame) && ticks > 0) {
        playTicks(shown, ticks);
        drawDemo(demoGame, view);
      }
    },
  };
}
