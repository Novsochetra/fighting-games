import { ION, inShader } from '../../art/model-colors.js';
import { plume } from './plume.js';

const SPREAD = 0.9;

const grain = `float grain(vec2 at){ vec2 cell=floor(at),part=fract(at); part*=part*(3.-2.*part);
    return mix(mix(hash(cell),hash(cell+vec2(1.,0.)),part.x),mix(hash(cell+vec2(0.,1.)),hash(cell+1.),part.x),part.y); }`;

const gather = `float wide=1.+${SPREAD.toFixed(2)}*far,spread=dot(here.xz,here.xz)/(wide*wide),left=1.-far;
      light+=exp(-spread*vec3(15.,5.,2.4))*vec3(left*left*left*left,left*left,left*left)*vec3(1.,vec2(smoothstep(-.06,.22,far)))*(1.+.3*sin(-here.y*2.4-uTime*26.))*smoothstep(1.,15.,at);`;

const color = `float across=aside*6.5,along=clamp(-(vEye.y+ray.y*middle),0.,vReach);
    float thread=grain(vec2(across,along*.22-uTime*5.))*.65+grain(vec2(across*2.3+7.,along*.4-uTime*9.))*.35;
    thread=smoothstep(.22,.8,thread);
    light=1.-exp(-light*stride*vec3(1.1,.12+1.9*thread,.05+1.5*thread));
    vec3 glow=${inShader(ION.core)}*light.x+${inShader(ION.beam)}*light.y+${inShader(ION.sheath)}*light.z;`;

export const ionFlame = () =>
  plume({ least: 3, grows: 15, widths: [1, 1 + SPREAD], looks: 9, helpers: grain, gather, color });
