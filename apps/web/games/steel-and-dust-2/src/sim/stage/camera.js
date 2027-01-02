import { VIEW_WIDTH } from '../../config.js';
import { clamp } from '../../lib/math.js';
import { isOnTheWay, leadHero } from '../coop/heroes.js';
import { gallopView, landingView } from '../gallop/view.js';
import { deckWay } from '../hazards/boat-motion.js';
import { holdsScreen } from '../ultimates/storm-timing.js';
import { currentZone, missionOf } from './mission.js';

const LANDED_HOLD = 24;

// two heroes on the road share the screen: the camera keeps their middle in the centre, and the
// screen's edges hold each one in, so neither can walk off and leave the other behind
function heroesMiddle(game) {
  const { player, partner } = game;
  if (isOnTheWay(player) && isOnTheWay(partner)) {
    return (player.x + partner.x) / 2 - VIEW_WIDTH / 2;
  }

  return leadHero(game).x - VIEW_WIDTH * 0.42;
}

// a zone may let the screen look on past its end (`looksOn`), so the bank ahead comes into view while a boat still
// carries the heroes to it, not all at once as it lands; and it goes with a hero who runs on to a door that stands
// past his boss's screen
function endOf(game, road) {
  const looksOn = game.gateRun?.way === 'out' || (game.stage && currentZone(game)?.looksOn);

  return game.arena && !looksOn ? game.arena.right : road.right;
}

// the camera keeps the hero a little left of center, inside the zone when one is running; past a
// ride it never looks back down the road the ride carried the heroes over. `back`: where it would be with
// the heroes that much further back
export function cameraTarget(game, back = 0) {
  const riding = gallopView(game);
  if (riding !== null) {
    return riding;
  }

  const road = { left: game.stage?.roadFrom ?? 0, right: missionOf(game).length };
  const { left } = game.arena ?? road;
  const wished = Math.max(heroesMiddle(game) - back, landingView(game));

  return clamp(wished, left, endOf(game, road) - VIEW_WIDTH);
}

// Red Storm's cuts cross the screen's own edges, and Night Viper and Blossom Ronin are all over it at
// once (`blowRush.still`), so it must not follow them
const isCrossed = ({ fighters }) =>
  fighters.some(
    ({ state, storm, blowRush, stateTime }) =>
      state === 'ult' && (blowRush?.still || (storm && holdsScreen(stateTime))),
  );

const hasLanded = (stage) => stage?.landed !== undefined && stage?.landed !== null;

// once a ride lands, the camera holds the picture the heroes arrived in until they walk off
// (`landed`, where they stood), so the screen they rode into does not slide away under them
function holdsStill(game) {
  const { stage } = game;
  if (isCrossed(game) || stage?.exit?.phase === 'ride') {
    return true;
  }

  return hasLanded(stage) && Math.abs(leadHero(game).x - stage.landed) < LANDED_HOLD;
}

export function updateCamera(game) {
  if (holdsStill(game)) {
    return;
  }

  if (hasLanded(game.stage)) {
    game.stage.landed = null;
  }

  // it goes along with a deck that carries them, as easing after it would have the deck tremble on the screen
  const camera = game.camera;
  const target = cameraTarget(game);
  camera.x += target - cameraTarget(game, deckWay(game));
  camera.x += (target - camera.x) * 0.12;
  if (Math.abs(target - camera.x) < 0.3) {
    camera.x = target;
  }
}
