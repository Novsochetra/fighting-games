const LASTS = 6;
// a wash at every blow would hide the False Naga, which takes most without flinching: its flash lights
// only bone and lamps (render/fighters/false-naga-body.js) and is not started afresh while it lasts
const POOL_LASTS = 14;

export function armorFlashOf({ def, armorFlash }) {
  return def.inPools ? armorFlash || POOL_LASTS : LASTS;
}
