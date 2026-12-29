import { GONG } from '../../data/gong-bearer.js';
import { shake } from '../fx/camera-fx.js';
import { addFloatText } from '../fx/effects.js';
import { addSoundRing } from '../fx/gong-ring.js';
import { addSparks } from '../fx/particles.js';
import { callBatStream } from '../hazards/bat-stream.js';
import { GONG_COLORS } from '../../art/gong-colors.js';

const STROKE_SOUNDS = ['gongBeat', 'gongBeatTwo', 'gongBeatThree'];

const followers = (game, caller) =>
  game.fighters.filter(
    (fighter) =>
      fighter !== caller && fighter.side === 'enemy' && fighter.state !== 'ko' && !fighter.def.boss,
  );

// where no roost can answer, the third stroke sends the others on faster for a while
function callRaidersOn(game, caller) {
  for (const fighter of followers(game, caller)) {
    fighter.hurriedUntil = fighter.animTime + GONG.hurryTicks;
    addFloatText(game, {
      x: fighter.x,
      y: fighter.y - 42,
      text: '!',
      color: GONG_COLORS.bright,
    });
  }
}

function call(game, caller) {
  if (!callBatStream(game)) {
    callRaidersOn(game, caller);
  }
}

function strike(game, fighter, move) {
  const stroke = move.strokes.indexOf(fighter.moveTime);
  const x = fighter.x + fighter.facing * GONG.ahead;
  const y = fighter.y - GONG.up;

  addSoundRing(game, { x, y, reach: GONG.ringReach[stroke], duration: 26 + stroke * 6 });
  addSparks(game, {
    x,
    y,
    count: 4 + stroke * 4,
    color: GONG_COLORS.flash,
    speed: 1.8 + stroke * 0.6,
  });

  shake(game, stroke, 6 + stroke * 2);
  game.io.sfx(STROKE_SOUNDS[stroke], false, { x });

  if (stroke === STROKE_SOUNDS.length - 1) {
    game.gongCalledAt ??= game.tickCount;
    call(game, fighter);
  }
}

export const GONG_CUES = [[(move, time) => Boolean(move.strokes?.includes(time)), strike]];
