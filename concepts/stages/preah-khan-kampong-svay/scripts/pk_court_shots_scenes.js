// What pk_court_shots.mjs keeps pictures of: each scene is a move of Krut's (or a walk) with the ticks to keep.
// The functions are sent to the page as their text (pk_court_shots_page.js), so they know only what is there
/* global court, goTo, play, hold, keep, along */
const later = (move, ticks, more) => ({ move, ticks, ...more });

export const SCENES = {
  walk: { walk: [-236, -190, -140, -90, -44, 0] },
  arrive: { arrive: [10, 40, 60, 100, 170] },
  buffet: later('krutBuffet', [14, 30, 36], { near: true }),
  swoop: later('krutSwoop', [30, 50, 74, 88, 104]),
  rise: later('krutRise', [14, 50, 90, 110, 130]),
  feathers: later('krutFeathers', [20, 40, 52, 70, 100]),
  low: later('krutLowPerch', [30, 60, 120], { hero: 150 }),
  gale: later('krutRear', [30, 50, 90, 150, 210]),
  perch: later('krutPerch', [30, 80, 134, 142, 200]),
  storm: later('krutIntoStorm', [30, 80, 120, 150, 180, 220, 260], { turned: true }),
  tempest: later('krutTempest', [40, 80, 120, 160, 200, 260], { turned: true }),
  calm: { calm: [40, 120, 200, 280, 340, 400, 460, 540, 640, 800], hero: 90 },
  // the storm's ends blown away
  fall: { calm: [10, 20, 30, 45, 60, 80], hero: 90, turned: true },
};

function isMet({ boss }) {
  return boss && !boss.entering && !boss.move;
}

function meetKrut({ hero, near, turned }) {
  const { game } = court;
  goTo(120);
  game.boss = null;
  for (let i = 0; i < 1200 && !isMet(game); i++) {
    play(1, hold);
  }

  const { boss: krut, player } = game;
  player.x = court.left + hero;
  player.facing = krut.x > player.x ? 1 : -1;
  if (near) {
    krut.x = player.x + 34;
  }

  if (turned) {
    krut.hp = krut.maxHp * 0.35;
    play(80, hold);
  }

  return krut;
}

async function walkIn(cameras) {
  const { game } = court;
  const kept = [];
  for (const camera of cameras) {
    goTo(camera + 160);
    play(50, () => {
      game.fighters = game.fighters.filter((one) => one.side !== 'enemy');
    });
    kept.push(await keep(camera));
  }

  return kept;
}

function arrival(ticks) {
  const { game } = court;
  goTo(120);
  game.boss = null;
  for (let i = 0; i < 1200 && !game.boss; i++) {
    play(1);
  }

  return along(ticks);
}

function playScene(scene) {
  if (scene.walk) {
    return walkIn(scene.walk);
  }

  if (scene.arrive) {
    return arrival(scene.arrive);
  }

  const krut = meetKrut(scene);
  if (scene.calm) {
    court.knockOut(court.game, krut, 1);

    return along(scene.calm);
  }

  court.startMove(court.game, krut, scene.move);

  return along(scene.ticks, hold);
}

export const SCENE_PARTS = [isMet, meetKrut, walkIn, arrival, playScene];
