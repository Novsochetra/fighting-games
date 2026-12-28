import { BOAT_KINDS } from '../../data/boats.js';
import { CROSSING } from '../../data/boats-banteay-chhmar.js';
import { clamp } from '../../lib/math.js';
import { heroesOf, leadHero } from '../coop/heroes.js';
import { shake } from '../fx/camera-fx.js';
import { currentZone, missionOf } from '../stage/mission.js';
import { standingEnemies } from '../stage/zones.js';
import { addSplash } from '../summons/splashes.js';
import { carries, sail } from './boat-motion.js';
import { takeDecks } from './boat-roofs.js';
import { crossingBoatOf } from './crossing.js';

export function awaitingHeroes(boat) {
  if (!BOAT_KINDS[boat.kind]?.crosses) {
    return boat;
  }

  const away = { quay: boat.x, x: boat.x + CROSSING.comeFrom, stage: 'waiting', absent: true };

  return { ...boat, ...away, time: 0, waited: 0 };
}

const zoneOf = (game, { mooring }) =>
  missionOf(game).zones.findIndex((zone) => mooring >= zone.left && mooring < zone.right);

function enter(boat, stage) {
  Object.assign(boat, { stage, time: 0 });
}

function bump(game, x) {
  shake(game, 2, 10);
  addSplash(game, { x, y: game.boats[0].y + 12 });
  game.io.sfx('crumble', false, { vol: 0.5, x });
}

// a road taken up past the crossing finds the boat already home, and one taken up past its quay finds
// it moored there
function waiting(game, boat) {
  boat.zone ??= zoneOf(game, boat);
  const { zoneIndex } = game.stage;
  if (zoneIndex < boat.zone) {
    return;
  }

  if (zoneIndex > boat.zone) {
    takeDecks(game, boat);
    enter(boat, 'carved');
    return;
  }

  boat.absent = false;
  const { x } = leadHero(game);
  if (x > boat.quay + 16) {
    const under = clamp(x - boat.width / 2, boat.quay, boat.mooring);
    sail(game, boat, under - boat.x);
    enter(boat, 'moored');
    return;
  }

  enter(boat, 'coming');
}

function coming(game, boat) {
  const gap = boat.x - boat.quay;
  const slowing = gap / CROSSING.comeSlow;
  const speed = clamp(slowing, CROSSING.comeLeast, CROSSING.comeSpeed);

  sail(game, boat, -Math.min(speed, gap));
  if (boat.x - boat.quay < 0.5) {
    sail(game, boat, boat.quay - boat.x);
    enter(boat, 'moored');
    bump(game, boat.x);
  }
}

function moored(_game, boat) {
  if (boat.sailing) {
    enter(boat, 'crossing');
  }
}

const isFightOver = (game) =>
  game.stage.waveIndex >= currentZone(game).waves.length - 1 &&
  !game.stage.spawnQueue.length &&
  standingEnemies(game) === 0;

function crossing(game, boat) {
  boat.speed = isFightOver(game) ? CROSSING.homeSpeed : undefined;
  if (boat.x >= boat.mooring - 0.5) {
    sail(game, boat, boat.mooring - boat.x);
    boat.sailing = false;
    enter(boat, 'arrived');
    bump(game, boat.x + boat.width);
    game.goArrowTime = 200;
  }
}

const isOff = (boat, hero) =>
  hero.out || hero.away || (!hero.airborne && hero.x >= boat.x + boat.width - 4);

function arrived(game, boat) {
  if (isFightOver(game) && heroesOf(game).every((hero) => isOff(boat, hero))) {
    enter(boat, 'backing');
  }
}

function unload(game, boat) {
  const shore = boat.mooring + boat.width + 8;
  const aboard = [...heroesOf(game), ...(game.loot ?? [])].filter(
    (thing) => thing.y === boat.y && thing.x >= boat.x && thing.x <= boat.x + boat.width,
  );
  for (const thing of aboard) {
    thing.x = shore;
  }
}

function backing(game, boat) {
  boat.time += 1;
  if (boat.time <= CROSSING.backTicks) {
    sail(game, boat, -CROSSING.backSpeed);
    return;
  }

  if (heroesOf(game).some((hero) => !hero.out && carries(boat, hero))) {
    return;
  }

  unload(game, boat);
  takeDecks(game, boat);
  boat.absent = true;
  enter(boat, 'turning');
  game.io.sfx('relief', false, { vol: 0.9, x: boat.x + boat.width / 2 });
}

function turning(game, boat) {
  boat.time += 1;
  if (boat.time >= CROSSING.turnTicks) {
    enter(boat, 'carved');
    shake(game, 1, 8);
  }
}

const STAGES = { waiting, coming, moored, crossing, arrived, backing, turning, carved() {} };

export function updateWarBoat(game) {
  const boat = crossingBoatOf(game);
  if (boat) {
    STAGES[boat.stage](game, boat);
  }
}
