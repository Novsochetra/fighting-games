import { missionOf } from './stage/mission.js';

// ticks a frame of his standing strip: one of four paces, by the tick his clock starts at
const PACES = [8, 9, 10, 11];

// on a road whose raiders keep apart (`raidersApart` on its mission) each breathes at a pace of his own, from
// wherever he is in it, so men who stop together do not rise and fall as one
export function giveBreath(game, raider) {
  if (missionOf(game).raidersApart) {
    raider.breath = PACES[raider.animTime % PACES.length];
  }

  return raider;
}

const STRIDES = [6, 7];

// nor do two who set off together, or walk one behind the other, tread as one
export function inHisStride({ breath, animTime }, { strips }, strip) {
  const ticks = STRIDES[breath % STRIDES.length];

  return breath ? ['walk', Math.floor(animTime / ticks) % strips.walk.frames] : strip;
}

export function inHisBreath({ breath, animTime }, { strips }, strip) {
  return breath ? ['idle', Math.floor(animTime / breath) % strips.idle.frames] : strip;
}
