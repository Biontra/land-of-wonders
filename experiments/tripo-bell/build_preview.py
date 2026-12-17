import numpy as np,trimesh,base64,json,pathlib,sys
HERE=pathlib.Path(__file__).resolve().parent
mesh=trimesh.load(HERE / 'bell-triposr.glb',force='mesh')
# TripoSR numerical scene is Z-up; convert to the game's Y-up.
v=np.array(mesh.vertices)[:,[0,2,1]]
v[:,2]*=-1
mn=v.min(0);mx=v.max(0)
v-=(mn+mx)/2
v*=1.52/(mx[1]-mn[1])
v[:,1]+=2.03
def enc(v):return json.dumps(base64.b64encode(v.tobytes()).decode())
indices=np.array(mesh.faces).astype('<u4').ravel()
pos=enc(v.astype('<f4'))
idx=enc(indices)
js=f'''var bellRaw=(s,C)=>new C(Uint8Array.from(atob(s),c=>c.charCodeAt(0)).buffer), bellGeo=null, bellTest=null;
function standBell(o,e){{
 if(!bellGeo){{bellGeo=new qr();bellGeo.setAttribute('position',new Fr(bellRaw({pos},Float32Array),3));bellGeo.setIndex(new Pr(bellRaw({idx},Uint32Array),1));bellGeo.computeVertexNormals();bellGeo.computeBoundingSphere()}}
 let m=vd.clone();m.color.set('#ba832d');m.onBeforeCompile=vd.onBeforeCompile;
 let b=new _i(bellGeo,m);b.castShadow=true;b.receiveShadow=true;o.add(b);if(e===0)bellTest=o;
}}
'''
html=pathlib.Path(sys.argv[1] if len(sys.argv)>1 else 'index.html').read_text()
s='function bm(e,t,n,r,i,a=q(cd))'
assert html.count(s)==1
html=html.replace(s,js+s)
original='Y(o,G,0,2.13,0,.6,.83,.6),J(o,`c`,G,0,1.61,0,.75,.18,.75),Y(o,U,0,1.39,0,.18)'
assert html.count(original)==1
html=html.replace(original,'e===0?standBell(o,e):('+original+')')
p='dd.render(cd,ld)'
assert html.count(p)==1
html=html.replace(p,"(window.__bellAngle!=null&&bellTest&&(()=>{let t=bellTest.position,a=window.__bellAngle;ld.position.set(t.x+5*Math.sin(a),t.y+3,t.z+5*Math.cos(a));ld.lookAt(t.x,t.y+1.95,t.z);window.__bellFrame=(window.__bellFrame||0)+1})()),"+p)
pathlib.Path('game-bell-preview.html').write_text(html)
print(len(mesh.faces),len(mesh.vertices),mn,mx)
