import { modelFinish, modelPaint } from '../sculpt/look.js';
import { ELBOW, HIP, KNEE, SHOULDER } from './joints.js';

const from = (joint, end) =>
  `vec3(${(end[0] - joint[0]).toFixed(4)}*aExt.y,${(end[1] - joint[1]).toFixed(4)},0.)`;

const TURN =
  'vec2 turned(vec2 p,float a){ float s=sin(a),c=cos(a); return vec2(p.x*c-p.y*s,p.x*s+p.y*c); }';

export const suitVertex = {
  attributes: `attribute vec4 iAnim; ${TURN}`,

  // iAnim: the step, how wide it is, how far in the air and how far the arms are drawn in
  vertex: `float part=aExt.x,phase=iAnim.x+(aExt.y>0.?0.:3.14159),wide=iAnim.y,fly=iAnim.z,limb=0.,joint=0.; vec3 q=p-aPivot,k=vec3(0.);
    if(part>.5&&part<1.5){ limb=-sin(phase)*wide*.72+fly*(.3+.12*aExt.y); joint=(max(0.,cos(phase))*1.15+.08)*wide+fly*.5; k=${from(HIP, KNEE)}; }
    else if(part>1.5&&part<2.5){ limb=sin(phase)*wide*.62+fly*.35; joint=-(.16+.8*wide)*(1.-fly*.6)-iAnim.w; k=${from(SHOULDER, ELBOW)}; }
    if(part>.5&&part<2.5){ q-=k; q.yz=turned(q.yz,joint*aExt.z); n.yz=turned(n.yz,joint*aExt.z); q+=k; q.yz=turned(q.yz,limb); n.yz=turned(n.yz,limb);
      if(part>1.5){ float r=aExt.y*(.02+.05*wide+.5*fly); q.xy=turned(q.xy,r); n.xy=turned(n.xy,r); } p=q+aPivot; }
    p.y+=abs(sin(iAnim.x))*wide*.045+sin(uTime*1.6)*.004*(1.-step(.5,part)*step(part,2.5));`,
};

const WINDOW = 'length((vObj.xy-vec2(.103,1.766))*mat2(.8,.6,-.6,.8)*vec2(1.,1.7))/.052';

export const suitFragment = {
  fragUniforms: 'uniform vec3 uSuit; uniform vec3 uStripe;',
  fragment: modelPaint({ cloth: 'uSuit', stripe: 'uStripe', window: WINDOW }),
  finish: modelFinish(),
};
