/* RealTree: the procedural tree used by the Woods & Timbers "How a tree grows" level.
   The branching method is adapted from EZ-Tree by Daniel Greenheck (MIT licence, https://github.com/dgreenheck/ez-tree),
   changed so that a tree can be regrown at any age and keep the same shape: every branch has its own random seed.
   Bark textures: Poly Haven (oak) and TextureCan (pine), both free to use. Leaf textures: EZ-Tree (MIT). */
window.RealTree=(function(){
const T=THREE;
function RNG(seed){let w=(123456789+seed)&0xffffffff,z=(987654321-seed)&0xffffffff;
  return function(max,min){if(max===undefined)max=1;if(min===undefined)min=0;
    z=(36969*(z&65535)+(z>>16))&0xffffffff;w=(18000*(w&65535)+(w>>16))&0xffffffff;
    let r=((z<<16)+(w&65535))>>>0;r/=4294967296;return(max-min)*r+min;};}
const frac=x=>x-Math.floor(x);
const UP=new T.Vector3(0,1,0),XA=new T.Vector3(1,0,0);

function generate(o){
  const B={v:[],n:[],uv:[],idx:[]},L={v:[],uv:[],idx:[],base:[],rnd:[]};
  const dec=o.type==='deciduous',lenDiv=dec?(o.lenDiv||2):1,D=Math.PI/180;
  const qForce=new T.Quaternion().setFromUnitVectors(UP,new T.Vector3(o.force.x,o.force.y,o.force.z).normalize());
  const queue=[{origin:new T.Vector3(),ori:new T.Euler(),length:o.length[0],radius:o.radius[0],level:0,sec:o.sections[0],seg:o.segments[0],seed:o.seed}];
  const v=new T.Vector3(),n=new T.Vector3(),qS=new T.Quaternion(),qT=new T.Quaternion();
  let leafN=0,maxY=0;

  function leaf(origin,ori,rng){
    const size=o.leaves.size*(1+rng(o.leaves.sizeVariance,-o.leaves.sizeVariance)),r=frac(Math.sin((leafN+++1)*12.9898)*43758.5453);
    const e=new T.Euler();
    for(const rot of(o.leaves.double?[0,Math.PI/2]:[0])){
      let i=L.v.length/3;e.set(0,rot,0);
      for(const [x,y] of [[-0.5,1],[-0.5,0],[0.5,0],[0.5,1]]){v.set(x*size,y*size,0).applyEuler(e).applyEuler(ori).add(origin);L.v.push(v.x,v.y,v.z);L.base.push(origin.x,origin.y,origin.z);L.rnd.push(r);}
      L.uv.push(0,1,0,0,1,0,1,1);L.idx.push(i,i+1,i+2,i,i+2,i+3);}
  }
  function along(sections,t){
    const k=Math.min(sections.length-2,Math.floor(t*(sections.length-1))),a=sections[k],b=sections[k+1]||a;
    const al=t*(sections.length-1)-k;
    const qa=new T.Quaternion().setFromEuler(a.ori),qb=new T.Quaternion().setFromEuler(b.ori);
    return{origin:new T.Vector3().lerpVectors(a.origin,b.origin,al),q:qa.slerp(qb,al),radius:(1-al)*a.radius+al*b.radius};
  }
  function spin(parentQ,angleDeg,radial){
    const q1=new T.Quaternion().setFromAxisAngle(XA,angleDeg*D),q2=new T.Quaternion().setFromAxisAngle(UP,radial);
    return new T.Euler().setFromQuaternion(parentQ.clone().multiply(q2.multiply(q1)));
  }
  function branch(b){
    const rng=RNG(b.seed),lrng=RNG(b.seed^0x5bd1e995),off=B.v.length/3;
    const ori=b.ori.clone(),origin=b.origin.clone(),secLen=b.length/b.sec/lenDiv,sections=[];
    const last=b.level===o.levels;
    for(let i=0;i<=b.sec;i++){
      let r=b.radius;
      if(i===b.sec&&last)r=0.001;else if(dec)r*=1-o.taper[b.level]*(i/b.sec);else r*=1-(i/b.sec);
      if(b.level===0&&o.flare){const y=i*secLen;r*=1+o.flare*Math.exp(-y/(b.radius*1.2));}
      for(let j=0;j<=b.seg;j++){const a=2*Math.PI*(j%b.seg)/b.seg;
        n.set(Math.cos(a),0,Math.sin(a)).applyEuler(ori);v.copy(n).multiplyScalar(r).add(origin);
        B.v.push(v.x,v.y,v.z);B.n.push(n.x,n.y,n.z);B.uv.push(j/b.seg*(o.barkU||1),i*secLen/(o.barkV||10));}
      if(origin.y>maxY)maxY=origin.y;
      sections.push({origin:origin.clone(),ori:ori.clone(),radius:r});
      origin.add(v.set(0,secLen,0).applyEuler(ori));
      const g=Math.max(1,1/Math.sqrt(Math.max(r,0.02)))*o.gnarliness[b.level];
      ori.x+=rng(g,-g);ori.z+=rng(g,-g);
      qS.setFromEuler(ori);qT.setFromAxisAngle(UP,o.twist[b.level]);qS.multiply(qT);
      qS.rotateTowards(qForce,o.force.strength/Math.max(r,0.02));ori.setFromQuaternion(qS);
    }
    const N=b.seg+1;
    for(let i=0;i<b.sec;i++)for(let j=0;j<b.seg;j++){const a=off+i*N+j,c=a+1,d=a+N,e=c+N;B.idx.push(a,d,c,c,d,e);}
    const tip=sections[sections.length-1];
    if(dec){
      if(!last)queue.push({origin:tip.origin,ori:tip.ori,length:o.length[b.level+1],radius:tip.radius,level:b.level+1,sec:b.sec,seg:b.seg,seed:(b.seed*31+7)|0});
      else leaf(tip.origin,tip.ori,lrng);
    }
    if(last){
      const ro=rng();
      for(let i=0;i<o.leaves.count;i++){const p=along(sections,rng(1,o.leaves.start));
        leaf(p.origin,spin(p.q,o.leaves.angle,2*Math.PI*(ro+i/o.leaves.count)),lrng);}
    }else{
      const lv=b.level+1,count=o.children[b.level],ro=rng();
      for(let i=0;i<count;i++){const t=rng(1,o.start[lv]),p=along(sections,t);
        queue.push({origin:p.origin,ori:spin(p.q,o.angle[lv],2*Math.PI*(ro+i/count)),
          length:o.length[lv]*(dec?1:1-t),radius:o.radius[lv]*p.radius,level:lv,sec:o.sections[lv],seg:o.segments[lv],seed:(b.seed*131+i*17+lv*7919+1)|0});}
    }
  }
  for(let qi=0;qi<queue.length;qi++)branch(queue[qi]);

  const bg=new T.BufferGeometry();
  bg.setAttribute('position',new T.Float32BufferAttribute(B.v,3));bg.setAttribute('normal',new T.Float32BufferAttribute(B.n,3));bg.setAttribute('uv',new T.Float32BufferAttribute(B.uv,2));
  bg.setIndex(B.v.length/3>65535?new T.Uint32BufferAttribute(B.idx,1):new T.Uint16BufferAttribute(B.idx,1));bg.computeBoundingSphere();
  // leaves: lit as one rounded crown, so the canopy shades like a real tree and not like a pile of flat cards
  const lg=new T.BufferGeometry(),ln=new Float32Array(L.v.length);
  let cx=0,cy=0,cz=0,m=L.base.length/3||1;for(let i=0;i<L.base.length;i+=3){cx+=L.base[i];cy+=L.base[i+1];cz+=L.base[i+2];}cx/=m;cy/=m;cz/=m;
  for(let i=0;i<L.v.length;i+=3){n.set(L.v[i]-cx,(L.v[i+1]-cy)*0.8+Math.abs(L.v[i+1]-cy)*0.35,L.v[i+2]-cz).normalize();ln[i]=n.x;ln[i+1]=n.y;ln[i+2]=n.z;}
  lg.setAttribute('position',new T.Float32BufferAttribute(L.v,3));lg.setAttribute('normal',new T.BufferAttribute(ln,3));lg.setAttribute('uv',new T.Float32BufferAttribute(L.uv,2));
  lg.setAttribute('aBase',new T.Float32BufferAttribute(L.base,3));lg.setAttribute('aRnd',new T.Float32BufferAttribute(L.rnd,1));
  lg.setIndex(L.v.length/3>65535?new T.Uint32BufferAttribute(L.idx,1):new T.Uint16BufferAttribute(L.idx,1));lg.computeBoundingSphere();
  return{branches:bg,leaves:lg,height:maxY,baseRadius:o.radius[0]};
}

/* materials: bark, leaves and the matching shadow material. They share one set of uniforms (time, wind, leaf size, autumn). */
function materials(tex,opt){
  opt=opt||{};
  const U={uTime:{value:0},uWind:{value:opt.wind===undefined?0.5:opt.wind},uLeaf:{value:1},uAutumn:{value:0}};
  const VPARS='attribute vec3 aBase;attribute float aRnd;uniform float uTime;uniform float uWind;uniform float uLeaf;varying float vRnd;\n';
  const VLEAF=`#include <begin_vertex>
    float ls=clamp(uLeaf*1.6-aRnd*0.6,0.0,1.0);
    transformed=aBase+(transformed-aBase)*ls;
    float ph=aBase.x*0.31+aBase.z*0.27+aBase.y*0.19;
    transformed.x+=uWind*(uv.y*(0.6*sin(uTime*2.3+ph*3.0)+0.3*sin(uTime*5.1+ph*5.0))+0.012*aBase.y*sin(uTime*0.9+ph*0.12));
    transformed.z+=uWind*(uv.y*(0.5*sin(uTime*1.9+ph*2.0))+0.008*aBase.y*sin(uTime*0.7+ph*0.1+1.0));
    vRnd=aRnd;`;
  const VBARK=`#include <begin_vertex>
    float ph=position.x*0.31+position.z*0.27+position.y*0.19;
    transformed.x+=uWind*0.012*position.y*sin(uTime*0.9+ph*0.12);
    transformed.z+=uWind*0.008*position.y*sin(uTime*0.7+ph*0.1+1.0);`;
  const toon=!!opt.toon;
  const bark=toon?new T.MeshToonMaterial({map:tex.bark||null,gradientMap:opt.ramp,color:new T.Color(opt.barkTint||0xffffff)})
    :new T.MeshStandardMaterial({map:tex.bark,normalMap:tex.barkN,roughness:0.95,metalness:0,color:new T.Color(opt.barkTint||0xffffff)});
  if(!toon&&tex.barkN)bark.normalScale=new T.Vector2(1.4,1.4);
  bark.onBeforeCompile=s=>{Object.assign(s.uniforms,U);s.vertexShader='uniform float uTime;uniform float uWind;\n'+s.vertexShader.replace('#include <begin_vertex>',VBARK);};
  const leaf=toon?new T.MeshToonMaterial({map:tex.leaf,gradientMap:opt.ramp,alphaTest:opt.alphaTest||0.5,side:T.DoubleSide,color:new T.Color(opt.leafTint||0xffffff)})
    :new T.MeshStandardMaterial({map:tex.leaf,alphaTest:opt.alphaTest||0.5,side:T.DoubleSide,roughness:0.8,metalness:0,color:new T.Color(opt.leafTint||0xffffff)});
  leaf.onBeforeCompile=s=>{Object.assign(s.uniforms,U);
    s.vertexShader=VPARS+s.vertexShader.replace('#include <begin_vertex>',VLEAF);
    s.fragmentShader='uniform float uAutumn;varying float vRnd;\n'+s.fragmentShader
      .replace('#include <normal_fragment_begin>',T.ShaderChunk.normal_fragment_begin.replace('normal = normal * faceDirection;',''))
      .replace('#include <map_fragment>',`#include <map_fragment>
        float lum=dot(diffuseColor.rgb,vec3(0.3,0.6,0.1));
        float am=clamp(uAutumn*1.7-vRnd*0.7,0.0,1.0);
        vec3 au=mix(vec3(0.90,0.52,0.06),vec3(0.55,0.11,0.03),fract(vRnd*7.3));
        diffuseColor.rgb=mix(diffuseColor.rgb,au*(0.3+lum*2.4),am);
        diffuseColor.rgb*=${toon?'0.9+0.2*step(0.5,fract(vRnd*3.7))':'0.82+0.36*fract(vRnd*3.7)'};`);};
  const depth=new T.MeshDepthMaterial({depthPacking:T.RGBADepthPacking,map:tex.leaf,alphaTest:opt.alphaTest||0.5});
  depth.onBeforeCompile=s=>{Object.assign(s.uniforms,U);s.vertexShader=VPARS+s.vertexShader.replace('#include <begin_vertex>',VLEAF);};
  // cartoon style: a dark outline round the trunk and branches (the same mesh, pushed out a little and drawn inside out)
  const line=new T.MeshBasicMaterial({color:opt.lineColor||0x2a1c12,side:T.BackSide});
  line.onBeforeCompile=s=>{Object.assign(s.uniforms,U);s.vertexShader='uniform float uTime;uniform float uWind;\n'+s.vertexShader.replace('#include <begin_vertex>',VBARK+'\n transformed+=normalize(normal)*'+(opt.lineWidth||0.22).toFixed(3)+';');};
  return{bark,leaf,depth,line,U,toon};
}
function meshes(geo,mats,shadow){
  const b=new T.Mesh(geo.branches,mats.bark),l=new T.Mesh(geo.leaves,mats.leaf),o=new T.Mesh(geo.branches,mats.line);o.frustumCulled=false;o.visible=!!mats.toon;
  b.castShadow=l.castShadow=shadow!==false;b.receiveShadow=true;l.receiveShadow=false;l.customDepthMaterial=mats.depth;l.frustumCulled=b.frustumCulled=false;
  return{b,l,o};
}
return{generate,materials,meshes};
})();
