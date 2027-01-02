import { CHASE_SCENE } from './tonle-sap-scene-chase.js';
import { FOREST_SCENE } from './tonle-sap-scene-forest.js';
import { MARKET_SCENE } from './tonle-sap-scene-market.js';
import { POOL_SCENE } from './tonle-sap-scene-pool.js';
import { VILLAGE_SCENE } from './tonle-sap-scene-village.js';
import { WRECK_SCENE } from './tonle-sap-scene-wreck.js';

// each Tonle Sap zone's own scene, in assets/backdrops/tonle-sap/: a near layer behind the fight
// and a front layer before it, each laid across its zone and only there
// (src/render/scene/zone-scenes.js). `lights` are the [x, y] spots in a layer where its lamps and
// lanterns burn, at the middle of each cluster of its brightest warm pixels; each glows with an
// additive halo that flickers
export const TONLE_SAP_SCENES = {
  village: VILLAGE_SCENE,
  market: MARKET_SCENE,
  chase: CHASE_SCENE,
  forest: FOREST_SCENE,
  wreck: WRECK_SCENE,
  pool: POOL_SCENE,
};

// the pictures its lights are laid from, in the folder's `fx/`
export const TONLE_SAP_FX = Object.values(TONLE_SAP_SCENES)
  .flatMap(({ ambient = [] }) => ambient)
  .flatMap(({ lights = [] }) => lights.map(({ name }) => name));
