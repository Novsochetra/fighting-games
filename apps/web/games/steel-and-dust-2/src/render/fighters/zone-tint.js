import { GROUND_Y } from '../../config.js';
import { FX_COLORS } from '../../art/fx-colors.js';
import { PAINTED_THEMES } from '../../art/painted-themes/index.js';
import { missionOf } from '../../sim/stage/mission.js';
import { isLostInCrowd } from './lost-in-crowd.js';

const zoneAt = (mission, x) => mission.zones.find((each) => x >= each.left && x < each.right);

function sceneOf(mission, view, zone) {
  const scenes = view.backdrops?.[mission.theme]?.zoneScenes?.byName;

  return zone && scenes ? scenes[zone.scene] : null;
}

const tintColor = (mission, themes, name) => (name && themes[mission.theme]?.tints?.[name]) || null;

function tintFrom(mission, entry, themes, rimName = null) {
  const [name, alpha, blend, ownRim = rimName] = entry ?? [];
  const color = tintColor(mission, themes, name);
  const rim = tintColor(mission, themes, ownRim);

  return color ? { color, alpha, ...(blend && { blend }), ...(rim && { rim }) } : null;
}

// where the zone's sun stands low behind the fight (`bossRim` of its scene: the colour's name and the sun's column with the
// screen locked), its boss has a thread of light along the edges that look to it
export function bossRimOf(game, view, { def, x }) {
  const mission = missionOf(game);
  const zone = def?.boss && mission ? zoneAt(mission, x) : null;
  const rim = zone && sceneOf(mission, view, zone)?.bossRim;

  return rim ? { color: FX_COLORS[rim.color], side: x > zone.left + rim.sun ? -1 : 1 } : null;
}

// for raiders whose sheets were painted for another light than their zone's
export function zoneEnemyTint(game, view, x, themes = PAINTED_THEMES) {
  const mission = missionOf(game);
  const scene = mission ? sceneOf(mission, view, zoneAt(mission, x)) : null;

  return mission ? tintFrom(mission, scene?.enemyTint, themes) : null;
}

// one on the bridge or the slab over a sunk place has no rock behind him to be set off from
function sunkTintOf(scene, zone, fighter) {
  const sunk = scene?.sunkTint;
  const below = fighter.y >= GROUND_Y;
  const inside = sunk?.spans.some(
    ([from, to]) => fighter.x >= zone.left + from && fighter.x <= zone.left + to,
  );

  return sunk && below && inside ? sunk : null;
}

// a hero lit up all white by a blow is lost in white water: a scene may keep him in his own colours,
// with a line of light round him instead (`hitRim`); and with a paler one (`crowdRim`) while a dark body lies
// behind him
export function heroTintOf(game, view, fighter, themes = PAINTED_THEMES) {
  const mission = missionOf(game);
  const scene = mission ? sceneOf(mission, view, zoneAt(mission, fighter.x)) : null;
  const isStruck = fighter.flashTime > 0;
  const name = isStruck ? scene?.hitRim : scene?.crowdRim;
  const rim = tintColor(mission, themes, name);

  return rim && (isStruck || isLostInCrowd(game, fighter)) ? { rim } : null;
}

// where the sun is nearly gone (`eclipse` of a backdrop) a zone's raiders stand in its tint, rimmed by the last of its
// light; the zone's own scene may name another tint for them
const eclipsedLook = (mission, view, zone) =>
  view.backdrops?.[mission.theme]?.eclipse?.zones[zone.scene]?.raiders;

function raiderTintOf(mission, view, zone) {
  const lit = eclipsedLook(mission, view, zone);
  const tint = sceneOf(mission, view, zone)?.raiderTint ?? lit?.tint;

  return tint ? { tint, rim: lit?.rim } : null;
}

export function enemyTintOf(game, view, fighter, themes = PAINTED_THEMES) {
  const mission = missionOf(game);
  const zone = mission ? zoneAt(mission, fighter.x) : null;
  if (zone && !fighter.def?.boss) {
    const sunk = sunkTintOf(sceneOf(mission, view, zone), zone, fighter);
    const own = sunk ?? raiderTintOf(mission, view, zone);
    if (own) {
      return tintFrom(mission, own.tint, themes, own.rim);
    }
  }

  return zoneEnemyTint(game, view, fighter.x, themes);
}
