import { PAINTED_BOXES } from '../../data/backdrops/painted-boxes/index.js';
import { loadBackdropImage as loadImage } from './backdrop-image.js';
import { loadFlow } from './layer-flows.js';
import { cutTufts } from './layer-stir.js';
import { loadFx } from './ambient/fx-sprite.js';

const boxOf = (folder, { name }) => PAINTED_BOXES[folder]?.[name] ?? null;

// a crown that stirs has its tufts cut as its picture loads; its boxes are the layer's own, as a
// picture already in hand loads before the layer's fields are on the piece
const readied = (loaders, { stir }) =>
  stir && ((piece) => Object.assign(piece, { tufts: cutTufts(loaders, { ...piece, stir }) }));

// the loaded image marks this same object ready, so the layer's own fields go onto it, and the
// water that pours over it is loaded beside it
function loadLayers(loaders, folder, layers = []) {
  return layers.map((layer) =>
    Object.assign(
      loadImage(loaders, `${folder}/${layer.name}.png`, readied(loaders, layer)),
      layer,
      {
        box: boxOf(folder, layer),
        flow: layer.flow ? loadFlow(loaders, folder, layer.flow) : null,
        robbed: loadRobbed(loaders, folder, layer),
      },
    ),
  );
}

const loadRobbed = (loaders, folder, { robbed, ...layer }) =>
  robbed ? loadLayers(loaders, folder, [{ ...layer, name: robbed }])[0] : null;

// the morning's plate is loaded with the scene, so it is in before the fight it ends; where only lamps go out the sky
// stays as it is
function loadDaybreak(loaders, folder, daybreak) {
  if (!daybreak) {
    return null;
  }

  const plate = daybreak.plate ? loadLayers(loaders, folder, [daybreak.plate])[0] : null;

  return { ...daybreak, plate };
}

const tintsOf = ({
  enemyTint = null,
  raiderTint = null,
  sunkTint = null,
  bossRim = null,
  hitRim = null,
  crowdRim = null,
}) => ({
  bossRim,
  enemyTint,
  raiderTint,
  sunkTint,
  hitRim,
  crowdRim,
});

const cutOf = (scene) => ({
  cutAt: scene.cutAt,
  cutBlend: scene.cutBlend ?? 0,
  cutFades: Boolean(scene.cutFades),
  cutGrain: Boolean(scene.cutGrain),
  skyTurn: scene.skyTurn ?? null,
  cutOwnStart: Boolean(scene.cutOwnStart),
  cutOwnEnd: Boolean(scene.cutOwnEnd),
});

export function loadZoneScenes(loaders, spec) {
  if (!spec.scenes) {
    return null;
  }

  const scenes = Object.entries(spec.scenes).map(([name, scene]) => [
    name,
    {
      plate: scene.plate ? loadLayers(loaders, spec.folder, [scene.plate])[0] : null,
      later: loadLayers(loaders, spec.folder, scene.later),
      layers: loadLayers(loaders, spec.folder, scene.layers),
      fronts: loadLayers(loaders, spec.folder, scene.fronts),
      ambient: scene.ambient ?? null,
      grade: scene.grade ?? null,
      whileLit: scene.whileLit ?? null,
      afterBoss: scene.afterBoss ?? null,
      phaseTwo: scene.phaseTwo ?? null,
      daybreak: loadDaybreak(loaders, spec.folder, scene.daybreak),
      ...cutOf(scene),
      frontsDim: Boolean(scene.frontsDim),
      airBlend: scene.airBlend ?? 0,
      roadDusk: scene.roadDusk ?? null,
      ...tintsOf(scene),
    },
  ]);

  return {
    byName: Object.fromEntries(scenes),
    halo: loadImage(loaders, `${spec.folder}/glow-halo.png`),
    fx: loadFx(loaders, spec),
  };
}

export function zoneScenePieces(zoneScenes) {
  if (!zoneScenes) {
    return [];
  }

  const scenes = Object.values(zoneScenes.byName);
  const layers = scenes.flatMap((scene) => [
    scene.plate,
    scene.daybreak?.plate,
    ...(scene.later ?? []),
    ...scene.layers,
    ...scene.fronts,
  ]);

  const flows = layers.map((layer) => layer?.flow).filter(Boolean);
  const robbed = layers.map((layer) => layer?.robbed).filter(Boolean);
  const fx = Object.values(zoneScenes.fx ?? {});

  return [...layers.filter(Boolean), ...robbed, ...flows, zoneScenes.halo, ...fx];
}
