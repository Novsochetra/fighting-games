import { CAVE_DARK } from '../../art/cave-colors.js';
import { inShader } from '../../art/model-colors.js';
import { MOST_OPENINGS } from './cave-shape.js';

// daylight comes in only by the openings: a place is in the sun when the line from it to the sun
// leaves by one of them
export const CAVE_LIGHT = `
uniform vec4 uOpening[${MOST_OPENINGS}]; uniform vec3 uOpeningOut[${MOST_OPENINGS}]; uniform vec4 uShaft[${MOST_OPENINGS}]; uniform vec3 uGlowPulse;
vec4 beamAt(vec3 place,vec4 seenA,vec4 seenB,float ragged){
  vec4 light=vec4(uSun,0.);
  for(int i=0;i<${MOST_OPENINGS};i++){
    float seen=i<4?seenA[i]:seenB[i-4],power=uShaft[i].w; if(seen<.04||uOpening[i].w<=0.||power<=.01) continue;
    vec3 ray=uShaft[i].xyz; float face=dot(ray,uOpeningOut[i]),far=dot(uOpening[i].xyz-place,uOpeningOut[i]),here=seen;
    if(far>0.){ vec3 spot=place+ray*(far/face)-uOpening[i].xyz; float edge=length(spot)/uOpening[i].w+ragged*.22; here=smoothstep(1.02,.86-min(.3,far*.004),edge)*smoothstep(.04,.4,seen); }
    if(here*power>light.w) light=vec4(ray,here*power);
  }
  return light;
}
vec3 caveLit(vec3 base,vec3 facing,vec3 place,vec4 inner,vec4 toward,vec4 beam,vec3 sunC){
  vec3 up=normalize(place),glow=mix(vec3(dot(inner.yzw,vec3(.3,.5,.2))),inner.yzw,.8); float day=smoothstep(-.1,.3,dot(up,uSun)),sky=inner.x,open=mix(.3,1.12,smoothstep(.12,.92,toward.w)),face=dot(facing,toward.xyz);
  vec3 color=base*sunC*max(dot(facing,beam.xyz)*.92+.08,0.)*beam.w*1.15*shadowAt(place+facing*.12);
  color+=base*uSkyCol*day*max(.62+.55*face+.12*dot(facing,up),.14)*open*(sky+sky*sky*.4)+base*uSunCol*day*sky*sky*.16;
  color+=base*glow*max(.6+.78*face+.08*dot(facing,up),.16)*open*uGlowPulse.x*1.35+base*${inShader(CAVE_DARK)};
  return color+lampOn(base,facing,place)+base*uFlash*sky;
}
`;
