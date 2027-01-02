import { VIEW_HEIGHT, VIEW_WIDTH } from '../../config.js';
import { drawAmbient } from './ambient/index.js';
import { sceneSpan } from './zone-scenes.js';
import { insideCut, zoneCut } from './zone-cut.js';
import { zoneShare } from './zone-plates.js';
import { shownAt } from './soft-cut.js';
import { gatheredAir, risingAir } from './gathering-air.js';
import { createPainter } from '../painter.js';
import { bossTurned } from '../../sim/brains/enemy/boss-kit.js';
import { holdsWaterBack } from '../../sim/bosses/false-naga-freed.js';
import { isGoingOut } from '../../sim/bosses/gravity-warden/end.js';
import { isStormGoing } from '../../sim/bosses/pressure-king/end.js';
import { hushAir } from './boss-hush.js';
import { isFightOver } from '../../sim/stage/loot-time.js';
import { isCourtLit } from '../../sim/stage/lamps.js';
import { airInShare, daybreakShare, easedAir, quenchAir } from './daybreak.js';
import { airGoesWithLight, airUnderLight } from './robbed-light.js';

const litAir = (game, zone, own) => (own?.whileLit && isCourtLit(game, zone) ? own.whileLit : []);

const isHolding = (boss) => holdsWaterBack(boss) || isGoingOut(boss) || isStormGoing(boss);

const isEndOver = (game) => isFightOver(game) && !isHolding(game.boss);

// the air a zone adds while its court's lamps burn (`whileLit`), as its boss turns (`phaseTwo`, the
// storm breaking) and once he is down (`afterBoss`)
function laterAir(game, zone, own) {
  const after = isEndOver(game)
    ? risingAir(own?.afterBoss ?? [], airInShare(game, own?.daybreak))
    : [];
  const turned = bossTurned(game.boss) && game.boss.state !== 'ko' ? (own?.phaseTwo ?? []) : [];

  return [...litAir(game, zone, own), ...turned, ...after];
}

function zoneAir(game, zone, own) {
  const daybreak = own.daybreak;
  const share = daybreakShare(game, daybreak);
  const later = zone.boss ? hushAir(laterAir(game, zone, own), game) : [];
  const air = easedAir([...own.ambient, ...later], { daybreak, share });

  return quenchAir(airGoesWithLight(own) ? airUnderLight(air, game) : air, { daybreak, share });
}

function airPlanes({ byName }) {
  const effects = Object.values(byName).flatMap((own) => [
    ...(own.ambient ?? []),
    ...(own.whileLit ?? []),
    ...(own.phaseTwo ?? []),
    ...(own.afterBoss ?? []),
  ]);

  return new Set(effects.map(({ plane }) => plane));
}

const planesOf = new WeakMap();

export function zonesHaveAir(backdrop, plane) {
  const zoneScenes = backdrop?.zoneScenes;
  if (!zoneScenes?.byName) {
    return false;
  }

  if (!planesOf.has(zoneScenes)) {
    planesOf.set(zoneScenes, airPlanes(zoneScenes));
  }

  return planesOf.get(zoneScenes).has(plane);
}

// on a ride under open sky the zone left's sky stays still while its ground sinks away, so what
// belongs to its ground (a fire basket's flames, `ride: false`) is not left burning in the air
export const airOnRide = (effects, riding) =>
  riding ? effects.filter((effect) => effect.ride !== false) : effects;

const airBlend = (byName, zone) => byName[zone?.scene]?.airBlend ?? 0;

// a zone's own air (`ambient` in its scene) moves only over its own stretch of road, laid out from
// its left wall, so a shaft set at an offset lands on that spot of the zone
export function drawSceneAir(painter, { scene, colors, plane }) {
  const { mission, backdrop, cameraX, game, stands, riding = false } = scene;
  const byName = backdrop.zoneScenes?.byName;
  if (!byName) {
    return;
  }

  mission.zones.forEach((zone, index) => {
    const own = byName[zone.scene];
    const effects =
      own?.ambient && gatheredAir(airOnRide(zoneAir(game, zone, own), riding), cameraX - zone.left);
    const span = sceneSpan(mission, index);
    if (!effects || span.to <= cameraX || span.from >= cameraX + VIEW_WIDTH) {
      return;
    }

    const tick = game.tickCount;
    const sprites = backdrop.zoneScenes.fx;
    const place = { cameraX: cameraX - zone.left, zoneLeft: zone.left };
    const air = { plane, tick, ...place, colors, game, sprites, stands };
    const edges = {
      ...span,
      blendFrom: airBlend(byName, mission.zones[index - 1]),
      blendTo: airBlend(byName, zone),
    };

    // what stands on a zone's far scenery (a lighthouse's beam, `withLayers`) ends where its layers
    // do, on the scene's cut, not where its air hands over
    const onLayers = effects.filter((effect) => effect.withLayers);
    const inAir = effects.filter((effect) => !effect.withLayers && !effect.lit);
    drawInside(painter, { edges, cameraX, air: { ...air, effects: inAir } });
    drawLit(painter, { effects, air, edges, share: zoneShare(mission, index, cameraX), cameraX });

    if (onLayers.length) {
      const cut = zoneCut(mission, backdrop.zoneScenes, index) ?? edges;
      drawInside(painter, { edges: cut, cameraX, air: { ...air, effects: onLayers } });
    }
  });
}

// light is added onto the picture, and a zone's air that fades over its edge is drawn apart first, where
// there is nothing yet to add it to. So lights that say so (`lit`) are laid straight on the road: one on
// a spot as strong as the air is there, one on the far plate (the sun's own glow) as its plate shows
function drawLit(painter, { effects, air, edges, share, cameraX }) {
  const lit = effects.filter((effect) => effect.lit);
  if (lit.length) {
    const shares = { plate: share, onSpot: (x) => shownAt(x, { cut: edges, cameraX }) };
    drawAmbient(painter, { ...air, effects: lit, shares });
  }
}

function drawInside(painter, { edges, cameraX, air }) {
  if (edges.blendFrom || edges.blendTo) {
    const isEmpty = !air.effects.some(({ plane }) => plane === air.plane);
    insideCut(painter.context, { cut: edges, cameraX, isEmpty }, (target) =>
      drawAmbient(painterOn(painter, target), air),
    );
  } else {
    insideSpan(painter.context, { span: edges, cameraX }, () => drawAmbient(painter, air));
  }
}

const painterOn = (painter, target) =>
  target === painter.context ? painter : createPainter(target, null);

const orEdge = (x, edge) => (Number.isFinite(x) ? x : edge);

function insideSpan(context, { span, cameraX }, draw) {
  // a canvas ignores a rect without an end, and a clip of nothing hides everything
  const left = orEdge(span.from - cameraX, 0);
  const right = orEdge(span.to - cameraX, VIEW_WIDTH);
  const width = orEdge(span.to - span.from, right - left);

  context.save();
  context.beginPath();
  context.rect(left, 0, width, VIEW_HEIGHT);
  context.clip();
  draw();
  context.restore();
}
