import {
  BLEND,
  FLOOR_BLEND,
  FLOOR_ROLL,
  MOST_CAVES,
  MOST_MOUTH_TUBES,
  ROUGH,
} from './cave-shape.js';
import { num } from '../shader-number.js';

const wave = ({ width, reach }, key) =>
  `${num(reach)}*noise3(place/${num(width)},uCaveNoise+${key})`;

const FAR_OFF = ROUGH[0].reach + ROUGH[1].reach + BLEND;

// the twin of field.js for the tunnels that reach the open air: the land is cut away just where
// the skin of the cave begins
export const HOLES = `
uniform vec4 uCaveBall[${MOST_CAVES}]; uniform vec4 uTubeFrom[${MOST_MOUTH_TUBES}]; uniform vec4 uTubeWay[${MOST_MOUTH_TUBES}]; uniform vec4 uTubeUp[${MOST_MOUTH_TUBES}]; uniform int uTubeEnds[${MOST_CAVES}]; uniform int uCaveNoise;
float leastOf(float one,float other,float blend){ float near=max(blend-abs(one-other),0.)/blend; return min(one,other)-near*near*blend*.25; }
float tubesAt(vec3 place,int first,int end,float rough,float roll){
  float space=1000.;
  for(int i=first;i<end;i++){
    vec3 from=place-uTubeFrom[i].xyz,way=uTubeWay[i].xyz; float share=clamp(dot(from,way)/dot(way,way),0.,1.),wide=mix(uTubeFrom[i].w,uTubeWay[i].w,share); vec3 off=from-way*share;
    float wall=length(off)-wide+rough*min(1.,wide/6.),ground=-dot(off,uTubeUp[i].xyz)-wide*uTubeUp[i].w+roll;
    space=leastOf(space,-leastOf(-wall,-ground,${num(FLOOR_BLEND)}),${num(BLEND)}); }
  return space;
}
float caveSpace(vec3 place){
  int first=0; float space=1000.;
  for(int i=0;i<${MOST_CAVES};i++){
    int end=uTubeEnds[i];
    if(end>first&&distance(place,uCaveBall[i].xyz)<uCaveBall[i].w){
      if(tubesAt(place,first,end,0.,0.)<${num(FAR_OFF)}) space=min(space,tubesAt(place,first,end,${wave(ROUGH[0], 0)}+${wave(ROUGH[1], 1)},${wave(FLOOR_ROLL[0], 5)})); }
    first=end; }
  return space;
}
`;
