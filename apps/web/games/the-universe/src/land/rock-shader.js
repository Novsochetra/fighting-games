export const ROCK = `
vec4 rockFace(vec3 place,vec3 up,float wide,int key){
  vec3 spot=(place-up*dot(place,up)*.45)/wide; ivec3 corner=ivec3(floor(spot-.5)); float best=9.; vec3 tilt=vec3(0.);

  for(int i=0;i<8;i++){ ivec3 cell=corner+ivec3(i&1,(i>>1)&1,(i>>2)&1); vec3 roll=vec3(rnd(cell,key),rnd(cell,key^0x51ab7),rnd(cell,key^0x2c9f3)); vec3 off=vec3(cell)+.12+.76*roll-spot; float far=dot(off,off); if(far<best){ best=far; tilt=roll-.5; } }

  return vec4(tilt,fract((tilt.x+tilt.y*1.7+tilt.z*2.3)*7.31));
}
vec3 rockColor(vec3 dark,vec3 pale,vec4 face,float layer,float grain){
  float share=smoothstep(.3,.7,layer*.55+face.w*.5); return mix(dark,pale,share)*(.74+.5*face.w)*grain;
}
`;
