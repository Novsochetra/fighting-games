import { heroesOf } from '../../../../src/sim/coop/heroes.js';
import { renderFrame } from '../../../../src/render/render-frame.js';
import { sceneLoaded } from '../../../../src/render/scene-loaded.js';
import { fixRandom } from '../../../scan/src/fixed-moment.js';
import { beatsPassed } from '../fight/beats-passed.js';
import { boxesOf } from '../fight/boxes.js';
import { openScene } from '../fight/play-scene.js';

const LOOK_MS = 50;
// the page is drawn and answers between two lots of ticks
const TICKS_AT_ONCE = 6;

const rest = (ms) => new Promise((resolve) => setTimeout(resolve, ms));
const blobOf = (canvas) => new Promise((resolve) => canvas.toBlob(resolve, 'image/png'));

const healthOf = (game) => heroesOf(game).map(({ hp }) => Math.round(hp));

function marksOf(game, { lab, before }) {
  const { boss } = game;
  const marks = boss.state === 'ko' ? [] : beatsPassed(boss, lab.beatsOf);
  const isHit = healthOf(game).some((hp, i) => hp < before.health[i]);
  if (boss.hp < before.boss) {
    marks.push('he is hit');
  }

  return isHit ? [...marks, 'hero is hit'] : marks;
}

function tellOf(game, { left }) {
  const { boss } = game;
  const [strip, frame] = boss.duel?.pose ?? ['', 0];

  return {
    move: boss.move?.name ?? 'Beaten',
    pose: `${strip} ${frame + 1}`,
    boss: [Math.round(boss.x - left), Math.round(boss.duel?.above ?? 0)],
    bossHealth: Math.round(boss.hp),
    hero: Math.round(game.player.x - left),
    heroState: game.player.state,
    heroHealth: healthOf(game),
  };
}

function takeTick(fight, { lab }) {
  const { game } = fight;
  const sounds = [];
  game.io.sfx = (key, big, options) => sounds.push({ key, big, options });

  const before = { health: healthOf(game), boss: game.boss.hp };
  fight.step();

  renderFrame(game, lab.view);
  const boxes = boxesOf(game, lab.blowsOf);

  return {
    ...{ picture: blobOf(lab.view.painter.context.canvas), boxes, sounds },
    ...{ marks: marksOf(game, { lab, before }), tell: tellOf(game, fight) },
    focus: { x: game.boss.x - game.camera.x, y: game.boss.y - 54 },
  };
}

export async function recordScene(lab, scene, { onFrames, isOff }) {
  fixRandom(window);
  const fight = openScene(lab, scene);
  while (!sceneLoaded(lab.view, fight.game)) {
    await rest(LOOK_MS);
  }

  const frames = [];
  while (frames.length < scene.ticks && !isOff()) {
    const last = Math.min(scene.ticks, frames.length + TICKS_AT_ONCE);
    while (frames.length < last) {
      frames.push(takeTick(fight, { lab }));
    }

    await frames[frames.length - 1].picture;
    onFrames(frames);
  }

  return frames;
}
