import { modelFinish, modelPaint } from '../sculpt/look.js';
import { CORE } from './gear.js';

const PLACE = '(vPos+uBase)';
const WINDOW = `length((vObj.xz-vec2(.36,2.35))*mat2(.95,.3,-.3,.95)*vec2(1.7,.8))/.42`;

// iAnim.y: how far the gear is out; the light ring is there only while it is in
export const craftLook = {
  attributes: 'attribute vec4 iAnim;',
  vertex: `if(aExt.x>.5&&aExt.x<1.5) p=mix(aPivot+(p-aPivot)*vec3(.35,.12,.8),p,iAnim.y);
    else if(aExt.x>1.5) p.xy=mix(p.xy,vec2(0.,${CORE.toFixed(1)}),iAnim.y);`,
  fragUniforms: 'uniform float uDrive; uniform vec3 uHull; uniform vec3 uTrim;',
  fragment: modelPaint({
    cloth: 'uHull',
    stripe: 'uTrim',
    window: WINDOW,
    place: PLACE,
    lamp: 'vCol*(vExt.z>.5?.4+uDrive*.7:1.)',
  }),
  finish: modelFinish(PLACE),
};
