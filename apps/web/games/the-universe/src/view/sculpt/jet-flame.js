import { JET, inShader } from '../../art/model-colors.js';
import { plume } from './plume.js';

const gather = `float wide=1.05*pow(1.-far,.6)+.02,spread=dot(here.xz,here.xz)/(wide*wide),bead=pow(.5+.5*cos(-here.y*3.6-.4),3.)*(1.-far);
      light+=exp(-spread*vec3(9.,4.,2.2))*vec3(.35+1.5*bead,1.,1.)*vec3(1.-far,1.-far*.7,1.)*smoothstep(0.,.12,1.-far);`;

const color = `light=1.-exp(-light*stride*vec3(1.6,1.1,.7));
    vec3 glow=${inShader(JET.core)}*light.x+${inShader(JET.body)}*light.y+${inShader(JET.edge)}*light.z;`;

export const jetFlame = () =>
  plume({ least: 1.8, grows: 3.2, widths: [1.25, 0.9], looks: 8, gather, color });
