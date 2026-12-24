import { VISOR_GOLD, VISOR_NIGHT, inShader } from '../../art/model-colors.js';

// the ground it reflects is gold, the sky above it night blue, with a window's light on it
const amberGlass = (
  place,
  window,
) => `vec3 see=normalize(${place}-uCam),up=normalize(${place}),r=reflect(see,n); float level=dot(r,up);
  vec3 day=vSunC*.5+skyAt(up); float bright=dot(day,vec3(.3,.5,.2));
  vec3 ground=${inShader(VISOR_GOLD)}*(.35+.65*smoothstep(-.05,-.9,level)),sky=${inShader(VISOR_NIGHT)}+skyAt(up)*vec3(.16,.13,.1)*smoothstep(0.,.9,level);
  float rim=pow(1.-max(dot(-see,n),0.),3.),window=smoothstep(1.,.4,${window});
  c=vec3(.004); glow=mix(ground,sky,smoothstep(-.1,.06,level))*bright+day*vec3(1.,.72,.4)*rim*.4+vec3(1.,.8,.52)*bright*window*.75+vSunC*pow(max(dot(r,uSun),0.),90.)*2.;`;

export const modelPaint = ({ cloth, stripe, window, place = 'vPos', lamp = 'vCol' }) =>
  `if(vExt.w<.5) c=vCol*${cloth}; else if(vExt.w>1.5&&vExt.w<2.5) c=vCol*${stripe};
  if(vExt.w>2.5&&vExt.w<3.5){ ${amberGlass(place, window)} }
  if(vExt.w>3.5){ c=vec3(0.); glow=${lamp}; }`;

// White in the shade of a blue sky went all blue, so most of that sky falls on it as grey; and in
// full sun it glowed like a lamp, so its light levels off below where the glow starts.
export const modelFinish = (place = 'vPos') =>
  `if(vExt.w<2.5){ vec3 up=normalize(${place}),eye=normalize(uCam-(${place})),sky=skyAt(up)*(.62+.38*dot(n,up)); float grey=dot(sky,vec3(.3,.5,.2)),edge=1.-max(dot(n,eye),0.);
    col+=c*(vec3(1.06,1.,.95)*grey-sky)*.62+sky*edge*edge*edge*.15+vSunC*sh*pow(max(dot(n,normalize(eye+uSun)),0.),36.)*max(dot(n,uSun),0.)*.08;
    float peak=max(col.r,max(col.g,col.b)); if(peak>.68) col*=(.68+.32*(1.-exp((.68-peak)*2.2)))/peak; }`;
