import { num } from '../shader-number.js';
import {
  CELLS,
  CLIFF,
  CUT_WIDTH,
  HUB_REACH,
  MOST_LINKS,
  NOISE_KEYS,
  RAGGED,
  ROLL,
  TALUS,
  WARP,
} from './shape.js';

// the twin of lift.js: what the player stands on and what the screen draws must be one shape. The
// bend is slow, so points a step apart share one, and its w is 0 where no ridge can be near
export const RIDGE = `
uniform highp sampler2D uRidgeCells; uniform highp sampler2D uRidgeLinks; uniform float uRidge; uniform float uRidgeSize;
ivec2 ridgeCell(vec3 aim){
  vec3 sizes=abs(aim); int axis=sizes.x>=sizes.y&&sizes.x>=sizes.z?0:sizes.y>=sizes.z?1:2;
  vec3 turned=axis==0?aim.xyz:axis==1?aim.yzx:aim.zxy; vec2 grid=clamp(floor((turned.yz/abs(turned.x)+1.)*${num(CELLS / 2)}),0.,${num(CELLS - 1)});
  return ivec2(int(grid.x)*${MOST_LINKS / 4},(axis*2+(turned.x<0.?1:0))*${CELLS}+int(grid.y));
}
float flankShare(float beyond){ float slope=1.-clamp((beyond-${num(TALUS.from)})/${num(TALUS.width)},0.,1.); return ${num(CLIFF.share)}*(1.-smoothstep(0.,${num(CLIFF.width)},beyond))+${num(1 - CLIFF.share)}*slope*slope; }
float crestTop(vec4 tops,float share){ share*=3.; return tops.x+(tops.y-tops.x)*smoothstep(0.,1.,share)+(tops.z-tops.y)*smoothstep(1.,2.,share)+(tops.w-tops.z)*smoothstep(2.,3.,share); }
vec4 ridgeBend(vec3 aim){
  if(uRidge<.5||texelFetch(uRidgeCells,ridgeCell(aim),0).x<-1.5) return vec4(0.);
  float radius=uRidgeSize; vec3 place=aim*radius/${num(WARP.width)}; int key=uSeed+${NOISE_KEYS.warp};
  return vec4(${num(WARP.reach)}/radius*vec3(noise3(place,key),noise3(place,key+1),noise3(place,key+2)),1.);
}
vec3 ridgeAt(vec3 aim,vec4 bend,float base,float detail){
  vec3 none=vec3(0.,0.,1000.); if(bend.w<.5) return none;

  float radius=uRidgeSize; vec3 spot=normalize(aim+bend.xyz);
  ivec2 cell=ridgeCell(spot); vec4 ids=texelFetch(uRidgeCells,cell,0); if(ids.x<0.) return none;

  float rag=${num(RAGGED[0].reach)}*(2.*abs(noise3(aim*radius/${num(RAGGED[0].width)},uSeed+${NOISE_KEYS.ragged}))-.35); if(detail*${num(RAGGED[1].width)}>radius) rag+=${num(RAGGED[1].reach)}*(2.*abs(noise3(aim*radius/${num(RAGGED[1].width)},uSeed+${NOISE_KEYS.ragged + 1}))-.35);

  float up=0.,cut=0.,crest=0.,path=1000.;
  for(int i=0;i<${MOST_LINKS};i++){
    if(i>0&&i%4==0) ids=texelFetch(uRidgeCells,cell+ivec2(i/4,0),0);
    float id=ids[i%4]; if(id<0.) break; int row=int(id);
    vec4 start=texelFetch(uRidgeLinks,ivec2(0,row),0),finish=texelFetch(uRidgeLinks,ivec2(1,row),0),tops=texelFetch(uRidgeLinks,ivec2(2,row),0),shape=texelFetch(uRidgeLinks,ivec2(3,row),0);
    vec3 way=finish.xyz-start.xyz; float share=clamp(dot(spot-start.xyz,way)/dot(way,way),0.,1.),far=distance(spot,normalize(start.xyz+way*share))*radius,len=finish.w*radius;
    float wide=start.w+(shape.y-start.w)*(1.-smoothstep(0.,${num(HUB_REACH)},share*len))+(shape.z-start.w)*(1.-smoothstep(0.,${num(HUB_REACH)},(1.-share)*len));
    float beyond=far-wide-rag,rise=(crestTop(tops,share)-base)*shape.x;
    up=max(up,rise*flankShare(beyond)); cut=min(cut,rise*(1.-smoothstep(0.,${num(CUT_WIDTH)},beyond)));
    crest=max(crest,shape.x*(1.-smoothstep(-3.,2.,beyond))); if(shape.x>.5) path=min(path,far);
  }

  float roll=detail*${num(ROLL.width)}>radius?${num(ROLL.reach)}*noise3(aim*radius/${num(ROLL.width)},uSeed+${NOISE_KEYS.roll})*crest:0.;
  return vec3(up+cut+roll/uRelief,crest,path);
}
float landAt(vec3 aim,vec4 bend,float detail,out vec3 ridge){ float high=heightAt(aim,detail); ridge=ridgeAt(aim,bend,high,detail); return high+ridge.x; }
float landAt(vec3 aim,vec4 bend,float detail){ vec3 ridge; return landAt(aim,bend,detail,ridge); }
`;
