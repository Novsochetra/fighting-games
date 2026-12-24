import { isWatching } from '../sim/dawn-story.js';

const TOP_SPEED = 9000;
const STORY_ENDS = 1085;

function onGround(game) {
  const { ground, now, hero, keys, planets, focus } = game;
  const { height, aboveSea } = game.heights();
  const isDown = keys.has('KeyC') || keys.has('KeyQ');

  return {
    isFlying: !!ground.fly,
    isSwimming: !!ground.swim,
    isUnder: !!ground.under,
    isGrounded: !!ground.grounded,
    rise: ground.vy,
    pace: ground.vel?.length() ?? 0,
    lift: Number(keys.has('Space')) - Number(isDown),
    stride: hero.phase,
    wind: now.wind,
    rain: now.rain,
    air: planets[focus].press,
    height,
    aboveSea,
  };
}

export function readScene(game, ui) {
  return {
    mode: game.mode,
    isStory: game.T < STORY_ENDS && isWatching(game.mode),
    throttle: Math.log1p(Math.abs(game.sail.speed)) / Math.log1p(TOP_SPEED),
    isPlaying: ui.playing,
    isLampOn: game.opt.lamp,
    isPanelOpen: !!ui.open,
    isGuideOpen: ui.guide.isOpen,
    isStudying: !!ui.card,
    ...(game.mode === 'ground' ? onGround(game) : null),
  };
}
