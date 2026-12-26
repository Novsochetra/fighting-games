import { liftOf } from '../input/lift-keys.js';
import { isWatching } from '../sim/dawn-story.js';

const STORY_ENDS = 1085;

function onGround(game) {
  const { ground, now, hero, keys, planets, focus } = game;
  const { height, aboveSea } = game.heights();

  return {
    isFlying: !!ground.fly,
    isSwimming: !!ground.swim,
    isUnder: !!ground.under,
    isGrounded: !!ground.grounded,
    rise: ground.vy,
    pace: ground.vel?.length() ?? 0,
    lift: liftOf(keys),
    stride: hero.phase,
    wind: now.wind,
    rain: now.rain,
    air: planets[focus].press,
    height,
    aboveSea,
  };
}

function inShip({ ship, opt }) {
  return { drive: ship.power, lift: ship.hover, rush: ship.warp, isShipShown: opt.ship };
}

export function readScene(game, ui) {
  return {
    mode: game.mode,
    isStory: game.T < STORY_ENDS && isWatching(game.mode),
    isPlaying: ui.playing,
    isLampOn: game.opt.lamp,
    isPanelOpen: !!ui.open,
    isGuideOpen: ui.guide.isOpen,
    isStudying: !!ui.card,
    ...(game.mode === 'ground' ? onGround(game) : inShip(game)),
  };
}
