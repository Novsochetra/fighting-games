import { apart, cross, dot, minus, scale, size, unit } from '../vectors.js';
import { waistOf } from './indoors.js';
import { caveName } from './theme.js';

const FARTHEST = 480;
const AT_THE_DOOR = 14;
const LABEL_UP = 11;
const UNDER_THE_BUTTONS = 140;
const FROM_EDGE = 116;
const ASIDE_HIGH = 0.33;

export function waysIn(caves, at) {
  if (caves.isInside(waistOf(at))) {
    return [];
  }

  return [...caves.views.values()].flatMap(({ plan }) => {
    const ways = plan.openings
      .filter(({ kind }) => kind !== 'arch')
      .map(({ at: spot, up = unit(spot), wide }) => ({
        far: apart(spot, at),
        at: scale(up, size(spot) + wide + 2),
      }))
      .sort((one, other) => one.far - other.far);
    const [near] = ways;

    return near && near.far > AT_THE_DOOR && near.far < FARTHEST
      ? [{ ...near, name: caveName(plan.theme) }]
      : [];
  });
}

const wordsFor = ({ name, far }) => `${name} ${Math.round(far / 5) * 5} m`;

function labelOver(game, way, bottom) {
  const spot = game.project(game.me.clone().set(...way.at));
  const isSeen =
    spot && spot.x > 0 && spot.x < game.size.w && spot.y > 0 && spot.y < game.size.h - bottom;

  return isSeen
    ? {
        x: spot.x,
        y: Math.max(spot.y - LABEL_UP, UNDER_THE_BUTTONS),
        text: wordsFor(way),
        cls: 'way',
        isCentered: true,
        rank: way.far,
      }
    : null;
}

function labelAside(game, way) {
  const [ahead, eyes] = [game.ground.heading, game.me].map(({ x, y, z }) => [x, y, z]);
  const isRight = dot(minus(way.at, eyes), cross(ahead, unit(eyes))) > 0;

  return {
    x: isRight ? game.size.w - FROM_EDGE : FROM_EDGE,
    y: game.size.h * ASIDE_HIGH,
    text: isRight ? `${wordsFor(way)} >` : `< ${wordsFor(way)}`,
    cls: 'way is-aside',
    isCentered: true,
    rank: way.far,
  };
}

export function caveLabels(game, bottom) {
  const { x, y, z } = game.me;
  const ways = waysIn(game.caves, [x, y, z]).sort((one, other) => one.far - other.far);
  const labels = ways.map((way) => labelOver(game, way, bottom)).filter(Boolean);

  return labels.length || !ways.length ? labels : [labelAside(game, ways[0])];
}
