import bpy,math,random,sys
import numpy as np
from mathutils import Vector,Matrix,Euler
KIND,RES,SPP=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
def base(n,c,r,m,em=0):
    M=bpy.data.materials.new(n);M.use_nodes=True;b=M.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=m
    if em:b.inputs['Emission Color'].default_value=(*c,1);b.inputs['Emission Strength'].default_value=em
    return M
GOLD=(1,.60,.17)
Z=[(-1.3,.10),(-.62,-.13),(-.34,.17),(.06,-.17),(.30,.15),(.66,-.10),(1.3,.12)]
zig=lambda z:np.interp(z,[a for a,_ in Z],[b for _,b in Z])
def duo(n,cg,cw,rg,rw,mg,mw):
    """moitie gauche classique, moitie droite or, faille lumineuse"""
    M=base(n,cw,rw,mw);t=M.node_tree;L=t.links.new;b=t.nodes['Principled BSDF'];a=t.nodes.new('ShaderNodeAttribute');a.attribute_name='d'
    g=t.nodes.new('ShaderNodeMath');g.operation='GREATER_THAN';g.inputs[1].default_value=0;L(a.outputs['Fac'],g.inputs[0])
    b2=t.nodes.new('ShaderNodeBsdfPrincipled');b2.inputs['Base Color'].default_value=(*cg,1);b2.inputs['Roughness'].default_value=rg;b2.inputs['Metallic'].default_value=mg
    m=t.nodes.new('ShaderNodeMixShader');L(g.outputs[0],m.inputs[0]);L(b.outputs[0],m.inputs[1]);L(b2.outputs[0],m.inputs[2])
    ab=t.nodes.new('ShaderNodeMath');ab.operation='ABSOLUTE';L(a.outputs['Fac'],ab.inputs[0]);le=t.nodes.new('ShaderNodeMath');le.operation='LESS_THAN';le.inputs[1].default_value=.03;L(ab.outputs[0],le.inputs[0])
    e=t.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=(1,.50,.09,1);e.inputs[1].default_value=4.5
    m2=t.nodes.new('ShaderNodeMixShader');L(le.outputs[0],m2.inputs[0]);L(m.outputs[0],m2.inputs[1]);L(e.outputs[0],m2.inputs[2]);L(m2.outputs[0],t.nodes['Material Output'].inputs[0]);return M
def kintsugi(n,c,r):
    M=base(n,c,r,.0);t=M.node_tree;L=t.links.new;b=t.nodes['Principled BSDF'];tc=t.nodes.new('ShaderNodeTexCoord')
    nz=t.nodes.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=3.2;nz.inputs['Detail'].default_value=5;L(tc.outputs['Object'],nz.inputs[0])
    mx=t.nodes.new('ShaderNodeVectorMath');mx.operation='MULTIPLY_ADD';mx.inputs[1].default_value=(.34,.34,.34);L(nz.outputs['Color'],mx.inputs[0]);L(tc.outputs['Object'],mx.inputs[2])
    vo=t.nodes.new('ShaderNodeTexVoronoi');vo.feature='DISTANCE_TO_EDGE';vo.inputs['Scale'].default_value=1.05;L(mx.outputs[0],vo.inputs[0])
    le=t.nodes.new('ShaderNodeMath');le.operation='LESS_THAN';le.inputs[1].default_value=.021;L(vo.outputs['Distance'],le.inputs[0])
    b2=t.nodes.new('ShaderNodeBsdfPrincipled');b2.inputs['Base Color'].default_value=(*GOLD,1);b2.inputs['Roughness'].default_value=.2;b2.inputs['Metallic'].default_value=1;b2.inputs['Emission Color'].default_value=(1,.5,.1,1);b2.inputs['Emission Strength'].default_value=1.1
    m=t.nodes.new('ShaderNodeMixShader');L(le.outputs[0],m.inputs[0]);L(b.outputs[0],m.inputs[1]);L(b2.outputs[0],m.inputs[2]);L(m.outputs[0],t.nodes['Material Output'].inputs[0]);return M
if KIND=='duo':A=duo('a',GOLD,(.80,.79,.74),.2,.42,1,0);B=duo('b',(.012,.012,.014),(.02,.02,.022),.2,.4,.5,0);joint=duo('j',(.25,.12,.02),(.10,.10,.10),.4,.7,1,0)
elif KIND=='kint':A=kintsugi('a',(.028,.030,.034),.3);B=kintsugi('b',(.008,.008,.009),.2);joint=base('j',(.004,.004,.004),.6,0)
else:A=base('a',(.83,.82,.78),.33,0);B=base('b',(.015,.015,.017),.22,0);joint=base('j',(.07,.07,.07),.6,0)
bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=1);ico=bpy.context.object;V=[v.co.normalized() for v in ico.data.vertices];E=[tuple(e.vertices) for e in ico.data.edges];T=[tuple(p.vertices) for p in ico.data.polygons];bpy.data.objects.remove(ico)
pt=lambda a,b:(V[a]*2+V[b])/3
faces=[]
for i in range(12):
    nb=[b if a==i else a for a,b in E if i in(a,b)];n=V[i];u=(V[nb[0]]-n*V[nb[0]].dot(n)).normalized();w=n.cross(u);nb.sort(key=lambda k:math.atan2(V[k].dot(w),V[k].dot(u)));faces.append(([pt(i,k) for k in nb],B))
for a,b,c in T:faces.append(([pt(a,b),pt(b,a),pt(b,c),pt(c,b),pt(c,a),pt(a,c)],A))
# un pentagone pile face camera
f0=V[0];ROT=(Euler((math.radians(-12),0,math.radians(14)))).to_matrix()@f0.rotation_difference(Vector((0,-1,0))).to_matrix()
if KIND=='roi':ROT=Euler((math.radians(10),0,math.radians(-12))).to_matrix()@f0.rotation_difference(Vector((0,-1,0))).to_matrix()
RM=np.array(ROT)
def surf(P,m,name):
    P=P@RM.T
    return P
def finir(v,f,m,smooth=True):
    v=np.asarray(v)@RM.T;d=v[:,0]-zig(v[:,2])
    if KIND=='duo':
        k=np.clip(1-np.abs(d)/.06,0,1);r=1-.13*k**.8;v=v*r[:,None];v[:,0]+=np.where(d>0,.035,-.035);v[:,2]+=np.where(d>0,.02,-.02)
    me=bpy.data.meshes.new('p');me.from_pydata(v.tolist(),[],f);me.materials.append(m);at=me.attributes.new('d','FLOAT','POINT');at.data.foreach_set('value',d.astype(np.float32));o=bpy.data.objects.new('p',me);sc.collection.objects.link(o);me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));return o
Q,R=26,34
for P,m in faces:
    C=sum(P,Vector())/len(P);K=len(P);M=K*Q;v=[];f=[]
    for r in range(R+1):
        s=(r/R)**.8;h=1-max(0,(s-.84)/.16)**2.4*.045
        for i in range(M):
            k=i//Q;t=(i%Q)/Q;q=P[k]*(1-t)+P[(k+1)%K]*t;v.append(tuple((C+(q-C)*s*.988).normalized()*h))
    for r in range(R):
        for i in range(M):f.append((r*M+i,r*M+(i+1)%M,(r+1)*M+(i+1)%M,(r+1)*M+i))
    finir(v,f,m)
n=300;v=[];f=[]
for j in range(n+1):
    for i in range(n):a=math.pi*j/n;b=2*math.pi*i/n;v.append((.957*math.sin(a)*math.cos(b),.957*math.sin(a)*math.sin(b),.957*math.cos(a)))
for j in range(n):
    for i in range(n):f.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
finir(v,f,joint)
if KIND=='roi':
    gold=base('g',GOLD,.16,1);rub=base('r',(.65,.01,.03),.05,.0);eme=base('e',(.0,.35,.14),.05,0);root=bpy.data.objects.new('c',None);sc.collection.objects.link(root)
    def add(o,m=None):
        o.parent=root
        if m:o.data.materials.append(m)
        for p in o.data.polygons:p.use_smooth=True
    NP=8;N=NP*48;v=[];f=[];H=14;r0=.66
    def top(a):
        u=(a/(2*math.pi)*NP)%1;w=abs(u-.5)*2;return .24+.50*(1-w)**1.25
    for j in range(H+1):
        for i in range(N):a=2*math.pi*i/N-math.pi/2+math.pi/NP;z=top(a+math.pi/2-math.pi/NP)*j/H;r=r0+.20*z;v.append((r*math.cos(a),r*math.sin(a),z))
    for j in range(H):
        for i in range(N):f.append((j*N+i,j*N+(i+1)%N,(j+1)*N+(i+1)%N,(j+1)*N+i))
    me=bpy.data.meshes.new('cr');me.from_pydata(v,[],f);o=bpy.data.objects.new('cr',me);sc.collection.objects.link(o);s=o.modifiers.new('s','SOLIDIFY');s.thickness=.045;s.offset=0;bv=o.modifiers.new('b','BEVEL');bv.width=.01;bv.segments=2;add(o,gold)
    for z,rr in((.02,.045),(.215,.028)):
        bpy.ops.mesh.primitive_torus_add(major_radius=r0+.2*z+.012,minor_radius=rr,major_segments=160,minor_segments=20,location=(0,0,z));add(bpy.context.object,gold)
    for i in range(NP):
        a=2*math.pi*i/NP-math.pi/2;z=.74;r=r0+.2*z
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.068,segments=32,ring_count=20,location=(r*math.cos(a),r*math.sin(a),z+.03));add(bpy.context.object,gold)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.062,segments=24,ring_count=16,location=((r0+.055)*math.cos(a),(r0+.055)*math.sin(a),.12));o=bpy.context.object;add(o,rub if i%2==0 else eme)
    root.location=(-.10,0,.70);root.rotation_euler=(math.radians(9),math.radians(-9),0)
def Ar(loc,e,c,sx,sy):
    l=bpy.data.lights.new('a','AREA');l.shape='RECTANGLE';l.energy=e;l.color=c;l.size=sx;l.size_y=sy;o=bpy.data.objects.new('a',l);o.location=loc;o.rotation_euler=(Vector((0,0,0))-Vector(loc)).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o)
Ar((-3.2,-4,3.6),300,(1,.97,.92),2.2,2.2);Ar((4.2,-2.2,1.2),230,(1,.86,.62),.8,4);Ar((-4.2,1.6,.5),300,(.35,1,.72),.8,4);Ar((3,3.4,2.6),380,(1,.8,.5),2,2);Ar((0,-5,-3.5),60,(1,.75,.45),4,1.2);Ar((0,-1,5),110,(1,1,1),3,1.2)
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.07,.055,.04,1);w.node_tree.nodes['Background'].inputs[1].default_value=.6
c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);o.location=(0,-9,.25);sc.collection.objects.link(o);sc.camera=o;tz=.0 if KIND!='roi' else .30;fr=2.55 if KIND!='roi' else 3.05
o.rotation_euler=(Vector((0,0,tz))-o.location).to_track_quat('-Z','Y').to_euler();c.lens=36*9/fr
r=sc.render;r.engine='CYCLES';r.film_transparent=True;r.resolution_x=r.resolution_y=RES;r.filepath=f'/tmp/claude-0/s/685965535136/scratchpad/foot/r-{KIND}.png';cy=sc.cycles;cy.samples=SPP;cy.use_denoising=True;cy.max_bounces=5;sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=.35
bpy.ops.render.render(write_still=True)
