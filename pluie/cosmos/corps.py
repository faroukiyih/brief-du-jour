# dormeur de lumière : corps MakeHuman (CC0) + cerveau fsaverage5 ; python corps.py corps|cerveau|drap W H SPP
import bpy,bmesh,sys,json,gzip,base64,re,zlib,numpy as np
from mathutils import Vector
W,H,SPP=map(int,sys.argv[2:5]);K=sys.argv[1]
V=[];F=[];g=''
for l in open('base.obj'):
    if l[:2]=='v ':V.append([float(x) for x in l.split()[1:4]])
    elif l[:2]=='g ':g=l[2:].strip()
    elif l[:2]=='f ' and g=='body':F.append([int(x.split('/')[0])-1 for x in l.split()[1:]])
V=np.array(V)
def tg(f,k):
    for l in open(f+'.target'):
        if l[0]!='#' and l.strip():
            a=l.split();V[int(a[0])]+=k*np.array([float(x) for x in a[1:4]])
tg('caucasian-male-young',1);tg('universal-male-young-averagemuscle-averageweight',1);tg('eye-left-closure',1);tg('eye-right-closure',1)
sk=json.load(open('default.mhskel'));wt=json.load(open('default_weights.mhw'))['weights'];bo=sk['bones'];jo=sk['joints']
def desc(b):
    r=[b]
    for n,x in bo.items():
        if x['parent']==b:r+=desc(n)
    return r
def tourne(b,ax,deg):
    w=np.zeros(len(V))
    for n in desc(b):
        for i,k in wt.get(n,[]):w[i]+=k
    w=np.clip(w,0,1);c=V[jo[bo[b]['head']]].mean(0)
    # les points d'articulation suivent
    for n in desc(b):
        for j in ('head','tail'):
            if not(n==b and j=='head'):w[jo[bo[n][j]]]=1
    a=np.radians(deg);u=np.array(ax,float);u/=np.linalg.norm(u);P=V-c
    R=P*np.cos(a)+np.cross(u,P)*np.sin(a)+np.outer(P@u,u)*(1-np.cos(a));V[:]=V+(R-P)*w[:,None]
for s,c in (('L',-1),('R',1)):
    tourne('upperarm01.'+s,(0,0,1),c*50);tourne('lowerarm01.'+s,(0,0,1),c*-8)
tourne('neck01',(1,0,0),6);tourne('head',(1,0,0),4)
used=sorted({i for f in F for i in f});mp={o:n for n,o in enumerate(used)}
hv=np.zeros(len(V))
for n in desc('head'):
    for i,k in wt.get(n,[]):hv[i]+=k
B=V[used];hd=V[[i for i in used if hv[i]>.9]]
def pos(p):  # couché sur le dos : y(haut du corps)->x, z(avant)->z
    p=np.asarray(p);return np.stack([p[:,1],p[:,0],p[:,2]],1)
B=pos(B);hd=pos(hd);print('corps',B.min(0),B.max(0),'tete',hd.min(0),hd.max(0))
zb=B[:,2].min()
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
def mesh(n,v,f,m,sm=True):
    me=bpy.data.meshes.new(n);me.from_pydata([tuple(x) for x in v],[],f);o=bpy.data.objects.new(n,me);sc.collection.objects.link(o);me.materials.append(m)
    if sm:me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    return o
def mat(n):
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;t.nodes.clear();return m,t,t.nodes.new('ShaderNodeOutputMaterial')
def emi(t,c,s):
    e=t.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=(*c,1);e.inputs[1].default_value=s;return e
def verre(n,c,s,pw,base):
    m,t,o=mat(n);lw=t.nodes.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.5
    p=t.nodes.new('ShaderNodeMath');p.operation='POWER';p.inputs[1].default_value=pw;t.links.new(lw.outputs['Facing'],p.inputs[0])
    a=t.nodes.new('ShaderNodeMath');a.operation='ADD';a.inputs[1].default_value=base;a.use_clamp=True;t.links.new(p.outputs[0],a.inputs[0])
    mx=t.nodes.new('ShaderNodeMixShader');t.links.new(a.outputs[0],mx.inputs[0]);t.links.new(t.nodes.new('ShaderNodeBsdfTransparent').outputs[0],mx.inputs[1]);t.links.new(emi(t,c,s).outputs[0],mx.inputs[2]);t.links.new(mx.outputs[0],o.inputs[0]);return m
nk=hd[:,0].min();F2=[[mp[i] for i in f] for f in F];F2=[f for f in F2 if B[f,0].min()>nk-3.95]
if K=='corps':
    b=mesh('corps',B,F2,verre('v',(.05,.38,1),1.5,2.2,.16))
    m,t,o=mat('fil');lp=t.nodes.new('ShaderNodeLightPath');ma=t.nodes.new('ShaderNodeMapRange');ma.inputs[1].default_value=.5;ma.inputs[2].default_value=2.5;ma.inputs[3].default_value=1;ma.inputs[4].default_value=0
    ma.clamp=True;t.links.new(lp.outputs['Transparent Depth'],ma.inputs[0]);mx=t.nodes.new('ShaderNodeMixShader');t.links.new(ma.outputs[0],mx.inputs[0]);t.links.new(t.nodes.new('ShaderNodeBsdfTransparent').outputs[0],mx.inputs[1]);t.links.new(emi(t,(.10,.55,1),1.25).outputs[0],mx.inputs[2]);t.links.new(mx.outputs[0],o.inputs[0]);w=mesh('fil',B,F2,m);M=w.modifiers.new('w','WIREFRAME');M.thickness=.011;M.use_even_offset=False;M.offset=0
if K=='ombre':
    m,t,o=mat('h');t.links.new(emi(t,(1,1,1),1).outputs[0],o.inputs[0]);mesh('corps',B,F2,m)
if K=='cerveau':
    def gii(f):
        s=gzip.open(f,'rt').read();out=[]
        for d in re.findall(r'<DataArray(.*?)</DataArray>',s,re.S):
            dt=np.float32 if 'FLOAT32' in d else np.int32;raw=re.search(r'<Data>(.*?)</Data>',d,re.S)[1];n=[int(x) for x in re.findall(r'Dim\d="(\d+)"',d)]
            by=base64.b64decode(raw);by=zlib.decompress(by) if 'GZip' in d else by;out.append(np.frombuffer(by,dt).reshape(n))
        return out
    D='n/nilearn/datasets/data/fsaverage5/';P=[];T=[];Q=[];n=0
    for h in('left','right'):
        a=gii(D+f'pial.{h}.gii.gz');p=[x for x in a if x.dtype==np.float32][0];f=[x for x in a if x.dtype==np.int32][0];q=gii(D+f'sulc.{h}.gii.gz')[0].ravel();P.append(p);T.append(f+n);Q.append(q);n+=len(p)
    P=np.concatenate(P);T=np.concatenate(T);Q=np.concatenate(Q);P=P-(P.max(0)+P.min(0))/2
    # fsaverage : x droite, y avant, z haut -> tête couchée : haut du crâne = +x, avant = +z
    s=(hd[:,2].max()-hd[:,2].min())*.72/(P[:,1].max()-P[:,1].min());P=np.stack([P[:,2],P[:,0],P[:,1]],1)*s
    top=hd[:,0].max();P+=np.array([top-.22-P[:,0].max(),0,(hd[:,2].min()+hd[:,2].max())/2-.10]);print('cerveau',P.min(0),P.max(0))
    m,t,o=mat('c');at=t.nodes.new('ShaderNodeAttribute');at.attribute_name='sulc';r=t.nodes.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.28;e[0].color=(1,.42,.72,1);e[1].position=.75;e[1].color=(.16,.004,.10,1);x=e.new(.48);x.color=(.85,.07,.38,1)
    t.links.new(at.outputs['Fac'],r.inputs[0]);E=emi(t,(1,1,1),1.5);t.links.new(r.outputs[0],E.inputs[0]);d=t.nodes.new('ShaderNodeBsdfPrincipled');d.inputs['Roughness'].default_value=.3;t.links.new(r.outputs[0],d.inputs[0]);ad=t.nodes.new('ShaderNodeAddShader');t.links.new(E.outputs[0],ad.inputs[0]);t.links.new(d.outputs[0],ad.inputs[1]);t.links.new(ad.outputs[0],o.inputs[0])
    b=mesh('c',P,T.tolist(),m);A=b.data.attributes.new('sulc','FLOAT','POINT');lo,hi=np.percentile(Q,[3,97]);A.data.foreach_set('value',np.clip((Q-lo)/(hi-lo),0,1).astype(np.float32))
    for p_,en in(((3,-6,6),250),((12,-5,2),160)):
        l=bpy.data.lights.new('l','AREA');l.energy=en;l.size=3;o_=bpy.data.objects.new('l',l);o_.location=Vector(p_)+Vector((top-3,0,0));o_.rotation_euler=(Vector((top-1,0,0))-o_.location).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o_)
if K!='cerveau':
    from scipy.ndimage import gaussian_filter,maximum_filter
    N=420;X=np.linspace(-9,17,N);Y=np.linspace(-6,7,int(N*.7));hz=np.full((len(Y),N),zb-.05)
    ix=np.clip(np.searchsorted(X,B[:,0]),0,N-1);iy=np.clip(np.searchsorted(Y,B[:,1]),0,len(Y)-1);np.maximum.at(hz,(iy,ix),np.minimum(B[:,2]+.12,1.25+.06*B[:,0]))
    XX,YY=np.meshgrid(X,Y);rs=np.random.RandomState(4);n=lambda s:(lambda a:a/a.std())(gaussian_filter(rs.randn(*hz.shape),s))
    plis=.10*np.sin(XX*1.1+YY*1.7+1.6*n(28))+.05*np.sin(XX*3.1-YY*2.2+2*n(16))
    me,t,o=mat('tissu');ho=mat('ho');ho[1].links.new(ho[1].nodes.new('ShaderNodeHoldout').outputs[0],ho[2].inputs[0]);ho[0].use_backface_culling=False;p=t.nodes.new('ShaderNodeBsdfPrincipled');p.inputs[0].default_value=(.018,.030,.16,1);p.inputs['Roughness'].default_value=.45;p.inputs['Sheen Weight'].default_value=.6;t.links.new(p.outputs[0],o.inputs[0])
    gr=lambda Z,ma,nm,mk=None:mesh(nm,np.stack([XX,YY,Z],-1).reshape(-1,3),[[j*N+i,j*N+i+1,(j+1)*N+i+1,(j+1)*N+i] for j in range(len(Y)-1) for i in range(N-1) if mk is None or mk[j,i]],ma)
    mt=gaussian_filter(np.full_like(hz,zb-.35),1)+plis*.6;neck=hd[:,0].min();cx=neck+1.15
    cou=1.35*np.exp(-((abs(XX-cx)/1.75)**4+(abs(YY)/2.9)**4))
    creux=.95*np.exp(-(((XX-cx-.05)/1.0)**2+(YY/1.0)**2));mt+=cou-creux*.62;K=='drap' and gr(mt,me,'matelas')
    # couverture jusqu'à la poitrine
    bord=(neck-3.0+.22*np.sin(Y*1.9)+.1*np.sin(Y*4.3+1))[:,None];h2=gaussian_filter(maximum_filter(hz,13),5.5)+.10+plis*.8;
    from scipy.ndimage import map_coordinates
    X2=X[0]+(bord-X[0])*np.linspace(0,1,N)[None]**.8;h3=map_coordinates(h2,[np.repeat(np.arange(len(Y))[:,None],N,1),(X2-X[0])/(X[1]-X[0])],order=1,mode='nearest')
    ou=np.clip((X2-bord+.42)/.42,0,1);h3+=.20*np.sin(ou*3.14)**.7-.10*ou
    mesh('couv',np.stack([X2,YY,h3],-1).reshape(-1,3),[[j*N+i,j*N+i+1,(j+1)*N+i+1,(j+1)*N+i] for j in range(len(Y)-1) for i in range(N-1)],me if K=='drap' else ho[0])
    for p_,c,en,sz in(((neck+1,-7,5),(.25,.45,1),900,5),((neck+6,4,4),(.75,.25,1),900,3),((-8,3,6),(.15,.6,1),900,5),((neck+1.4,-.6,1.9),(1,.25,.6),60,1)):
        l=bpy.data.lights.new('l','AREA');l.energy=en;l.size=sz;l.color=c;o_=bpy.data.objects.new('l',l);o_.location=p_;o_.rotation_euler=(Vector((neck-.5,0,zb))-Vector(p_)).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o_)
c=bpy.data.cameras.new('c');c.lens=58;co=bpy.data.objects.new('c',c);sc.collection.objects.link(co);sc.camera=co
ne=hd[:,0].min();ci=Vector((ne-.35,0,.55));co.location=Vector((ne+.3,-14.2,3.6));co.rotation_euler=(ci-co.location).to_track_quat('-Z','Y').to_euler()
if H>W:ci=Vector((ne+.55,0,.35));co.location=Vector((ne+.9,-14.2,3.6));co.rotation_euler=(ci-co.location).to_track_quat('-Z','Y').to_euler();c.lens=52
sc.render.engine='CYCLES';sc.cycles.samples=SPP;sc.cycles.use_denoising=K=='drap';sc.cycles.transparent_max_bounces=40;sc.cycles.use_adaptive_sampling=True;sc.render.film_transparent=True;sc.view_settings.view_transform='Standard'
sc.render.resolution_x=W;sc.render.resolution_y=H;sc.render.filepath=f'{sys.argv[5] if len(sys.argv)>5 else "e"}-{K}.png';sc.render.image_settings.color_mode='RGBA';bpy.ops.render.render(write_still=True);print('FAIT',K)
