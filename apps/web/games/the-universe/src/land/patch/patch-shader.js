import { LAND_UNIFORMS, HEIGHT, NOISE } from '../../view/glsl.js';
import { RIDGE } from '../ridge/ridge-shader.js';
import { num } from '../shader-number.js';
import { GRID, POINTS, SHEET, SHELVES } from './patch-shape.js';

const SEA_BED_DETAIL = 60;

export const FACE_WAY = `
vec3 faceDir(float f,vec2 q){ q=tan(q*.7853981634); vec3 d; if(f<.5) d=vec3(1.,q.y,-q.x); else if(f<1.5) d=vec3(-1.,q.y,q.x); else if(f<2.5) d=vec3(q.x,1.,-q.y); else if(f<3.5) d=vec3(q.x,-1.,q.y); else if(f<4.5) d=vec3(q,1.); else d=vec3(-q.x,q.y,-1.); return normalize(d); }
`;

const SHELF = `ivec2 shelfOf(float slot){ int place=int(slot); return ivec2(place%${SHELVES},place/${SHELVES})*${POINTS}; }`;

// Safari's own packUnorm2x16 and packSnorm2x16 gave only zeros (iOS 26.3), so two numbers are put in
// one by hand
const SPANS = {
  way: 'vec4(-1.,1.,-1.,1.)',
  ridge: 'vec4(-4.,4.,0.,1.)',
  path: 'vec4(0.,1000.,-1.,1.)',
};
const PACK = `uint pack(vec2 pair,vec4 span){ uvec2 steps=uvec2(clamp((pair-span.xz)/(span.yw-span.xz),0.,1.)*65535.+.5); return steps.x|(steps.y<<16u); }`;
const UNPACK = `vec2 unpack(uint both,vec4 span){ return span.xz+vec2(both&65535u,both>>16u)/65535.*(span.yw-span.xz); }`;

export const SHAPE_VERT = `
precision highp float; precision highp int;
in vec4 aPatch; in float aDetail; in float aSlot;
flat out vec4 vPatch; flat out float vDetail; flat out ivec2 vShelf;
${SHELF}
void main(){
  vPatch=aPatch; vDetail=aDetail; vShelf=shelfOf(aSlot);
  gl_Position=vec4((vec2(vShelf)+position.xy*${num(POINTS)})/${num(SHEET)}*2.-1.,0.,1.);
}`;

// whole numbers hold the exact bits, and every WebGL 2 can draw to them: a phone may not be able to
// draw to floats
export const SHAPE_FRAG = `
precision highp float; precision highp int;
uniform float uRadius; uniform float uRelief;
${LAND_UNIFORMS}${FACE_WAY}${NOISE}${HEIGHT}${RIDGE}
flat in vec4 vPatch; flat in float vDetail; flat in ivec2 vShelf;
layout(location=0) out highp uvec4 shape;
${PACK}
vec2 folded(vec3 n){ n/=abs(n.x)+abs(n.y)+abs(n.z); vec2 side=vec2(n.x<0.?-1.:1.,n.y<0.?-1.:1.); return n.z<0.?(1.-abs(n.yx))*side:n.xy; }
void main(){
  vec2 grid=vec2(ivec2(gl_FragCoord.xy)-vShelf)/${num(GRID)};
  vec3 d=faceDir(vPatch.w,vPatch.xy+grid*vPatch.z),ridge;
  float e=max(vPatch.z*.785/${num(GRID)}*.8,.35/uRadius);
  vec3 t1=normalize(cross(abs(d.y)<.9?vec3(0.,1.,0.):vec3(1.,0.,0.),d)),t2=cross(d,t1);

  vec4 bend=ridgeBend(d); float h=landAt(d,bend,vDetail,ridge),hx=landAt(normalize(d+t1*e),bend,vDetail),hy=landAt(normalize(d+t2*e),bend,vDetail);
  float k=uRelief/(e*uRadius); vec3 n=normalize(d-t1*(hx-h)*k-t2*(hy-h)*k);
  float bed=vDetail>${num(SEA_BED_DETAIL)}?landAt(d,bend,${num(SEA_BED_DETAIL)}):h;

  shape=uvec4(floatBitsToUint(h),pack(folded(n),${SPANS.way}),pack(ridge.xy,${SPANS.ridge}),pack(vec2(ridge.z,bed-h),${SPANS.path}));
}`;

export const SHAPE = `
attribute vec4 aPatch; attribute float aSlot; attribute vec3 aGrid; uniform highp usampler2D uShapes;
${SHELF}${FACE_WAY}${UNPACK}
uvec4 shapeHere(){ return texelFetch(uShapes,shelfOf(aSlot)+ivec2(aGrid.xy*${num(GRID)}+.5),0); }
float heightOf(uvec4 shape){ return uintBitsToFloat(shape.x); }
float bedOf(uvec4 shape){ return uintBitsToFloat(shape.x)+unpack(shape.w,${SPANS.path}).y; }
vec3 ridgeOf(uvec4 shape){ return vec3(unpack(shape.z,${SPANS.ridge}),unpack(shape.w,${SPANS.path}).x); }
vec3 normalOf(uvec4 shape){ vec3 n=vec3(unpack(shape.y,${SPANS.way}),1.); n.z-=abs(n.x)+abs(n.y); float under=max(-n.z,0.); n.xy+=vec2(n.x<0.?under:-under,n.y<0.?under:-under); return normalize(n); }
`;
