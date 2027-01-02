import bpy,math,random,sys
import numpy as np
from mathutils import Vector,Euler,noise
KIND,W,H,SPP=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);R=random.Random(3)
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
def M(n,c,r=.6,m=0,em=0,var=0,tr=0):
    a=bpy.data.materials.new(n);a.use_nodes=True;t=a.node_tree;b=t.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=m
    if em:b.inputs['Emission Color'].default_value=(*c,1);b.inputs['Emission Strength'].default_value=em
    if var:
        o=t.nodes.new('ShaderNodeObjectInfo');h=t.nodes.new('ShaderNodeHueSaturation');h.inputs['Color'].default_value=(*c,1);mr=t.nodes.new('ShaderNodeMapRange');mr.inputs[3].default_value=1-var;mr.inputs[4].default_value=1+var;t.links.new(o.outputs['Random'],mr.inputs[0]);t.links.new(mr.outputs[0],h.inputs['Value']);t.links.new(h.outputs[0],b.inputs['Base Color'])
    return a
SOIR=KIND=='soir'
vert=[M('v1',(.035,.105,.022),.5,var=.45),M('v2',(.055,.135,.03),.5,var=.4),M('v3',(.10,.13,.045),.6,var=.3)];blanc=M('bl',(.80,.80,.76),.75,var=.12);terre=M('t',(.012,.022,.008),.95);tb=M('tb',(.45,.45,.42),.95)
def touffe(s,mats,l0,l1):
    q=random.Random(s);v=[];f=[];mi=[]
    for _ in range(46):
        a=q.random()*6.283;r=.017*math.sqrt(q.random());x,y=r*math.cos(a),r*math.sin(a);l=q.uniform(l0,l1);b=q.random()*6.283;k=q.uniform(.2,1.1)*l;d=(math.cos(b),math.sin(b));w=q.uniform(.0008,.0014);px,py=-d[1]*w,d[0]*w;i=len(v)
        for u,ww in((0,1),(.5,.9),(.85,.55)):
            X=x+d[0]*k*u*u;Y=y+d[1]*k*u*u;Zz=l*u*(1-.25*u);v+=[(X-px*ww,Y-py*ww,Zz),(X+px*ww,Y+py*ww,Zz)]
        v.append((x+d[0]*k,y+d[1]*k,l*.76));f+=[(i,i+1,i+3,i+2),(i+2,i+3,i+5,i+4),(i+4,i+5,i+6)];mi+=[q.choice([0,0,1,1,2])%len(mats)]*3
    me=bpy.data.meshes.new('h');me.from_pydata(v,[],f)
    for m in mats:me.materials.append(m)
    me.polygons.foreach_set('material_index',mi);return me
VT=[touffe(i,vert,.018,.034) for i in range(7)];BT=[touffe(50+i,[blanc],.014,.027) for i in range(5)]
# lignes : distance signee
if KIND=='haut':
    an=math.radians(-31);demi=.075;L=lambda x,y:abs(-x*math.sin(an)+y*math.cos(an)+.005)<demi+.007*noise.noise((x*30,y*30,0));zone=(-.85,.85,-.85,.85);pas=.0135
elif KIND=='large':
    L=lambda x,y:(abs(y-.05+.10*x)<.055+.006*noise.noise((x*25,y*25,0))) or (abs(math.hypot(x-1.75,y+.62)-.95)<.05+.006*noise.noise((x*25,y*25,2)) and y<0);zone=(-2.1,2.1,-1.15,3.2);pas=.0175
else:
    L=lambda x,y:abs(y-.02-.10*x)<.05+.006*noise.noise((x*25,y*25,0));zone=(-1.6,1.6,-.75,5.5);pas=.0175
x0,x1,y0,y1=zone;y=y0
while y<y1:
    loin=1+max(0,(y-1.0))*.55 if KIND!='haut' else 1;x=x0*(1+max(0,y)*.45 if KIND!='haut' else 1);xf=-x
    while x<xf:
        X=x+R.uniform(-.5,.5)*pas*loin;Y=y+R.uniform(-.5,.5)*pas*loin;o=bpy.data.objects.new('h',R.choice(BT if L(X,Y) else VT));o.location=(X,Y,0);o.rotation_euler[2]=R.random()*6.283;s=R.uniform(.8,1.2)*(1+.25*noise.noise((X*4,Y*4,5)))*(loin**.7);o.scale=(s*loin**.4,s*loin**.4,s);sc.collection.objects.link(o);x+=pas*loin
    y+=pas*loin
bpy.ops.mesh.primitive_plane_add(size=120,location=(0,0,-.001));bpy.context.object.data.materials.append(terre if not SOIR else M('ts',(.018,.035,.012),.95))
# ballon
or_=M('or',(.60,.36,.07),.32,.75);cuir=M('cu',(.78,.76,.70),.42);jo=M('jo',(.16,.15,.13),.8);noir=M('no',(.02,.02,.022),.35)
bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=1);ico=bpy.context.object;V=[v.co.normalized() for v in ico.data.vertices];E=[tuple(e.vertices) for e in ico.data.edges];T=[tuple(p.vertices) for p in ico.data.polygons];bpy.data.objects.remove(ico)
pt=lambda a,b:(V[a]*2+V[b])/3;F=[]
for i in range(12):
    nb=[b if a==i else a for a,b in E if i in(a,b)];n=V[i];u=(V[nb[0]]-n*V[nb[0]].dot(n)).normalized();w=n.cross(u);nb.sort(key=lambda k:math.atan2(V[k].dot(w),V[k].dot(u)));F.append(([pt(i,k) for k in nb],or_))
for a,b,c in T:F.append(([pt(a,b),pt(b,a),pt(b,c),pt(c,b),pt(c,a),pt(a,c)],cuir))
root=bpy.data.objects.new('r',None);sc.collection.objects.link(root)
for P,m in F:
    C=sum(P,Vector())/len(P);K=len(P);Q=12;N=K*Q;v=[];f=[]
    for r in range(17):
        s=(r/16)**.8;h=1-max(0,(s-.86)/.14)**2.3*.028
        for i in range(N):k=i//Q;t=(i%Q)/Q;q=P[k]*(1-t)+P[(k+1)%K]*t;v.append(tuple((C+(q-C)*s*.99).normalized()*h))
    for r in range(16):
        for i in range(N):f.append((r*N+i,r*N+(i+1)%N,(r+1)*N+(i+1)%N,(r+1)*N+i))
    me=bpy.data.meshes.new('p');me.from_pydata(v,[],f);me.materials.append(m);me.polygons.foreach_set('use_smooth',[True]*len(f));o=bpy.data.objects.new('p',me);o.parent=root;sc.collection.objects.link(o)
bpy.ops.mesh.primitive_uv_sphere_add(radius=.972,segments=64,ring_count=32);o=bpy.context.object;o.data.materials.append(jo);o.parent=root
root.scale=(.11,)*3;root.rotation_euler=(.35,.55,.4)
def li(t,e,c,**k):
    l=bpy.data.lights.new('l',t);l.energy=e;l.color=c;o=bpy.data.objects.new('l',l);sc.collection.objects.link(o)
    for a,b in k.items():
        if a in('location','rotation_euler'):setattr(o,a,b)
        else:setattr(l,a,b)
    return o
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;bg=w.node_tree.nodes['Background'];c=bpy.data.cameras.new('c');cam=bpy.data.objects.new('c',c);sc.collection.objects.link(cam);sc.camera=cam
def vise(p,t):cam.location=p;cam.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler()
if KIND=='haut':
    root.location=(0,0,.118);li('SUN',4.6,(1,.93,.82),rotation_euler=(math.radians(32),math.radians(-40),0),angle=.012);bg.inputs[0].default_value=(.35,.5,.75,1);bg.inputs[1].default_value=.35
    vise((0,-.95,2.1),(.015,.0,.07));c.lens=165 if len(sys.argv)>5 else 128
elif KIND=='large':
    root.location=(.30,.0,.118);li('SUN',3.6,(1,.95,.86),rotation_euler=(math.radians(38),math.radians(-35),0),angle=.03);bg.inputs[0].default_value=(.45,.58,.75,1);bg.inputs[1].default_value=.5
    vise((0,-1.75,.95),(0,.33,0));c.lens=42;c.dof.use_dof=True;c.dof.focus_distance=2.0;c.dof.aperture_fstop=4
else:
    root.location=(0,.0,.118)
    t=w.node_tree;tc=t.nodes.new('ShaderNodeTexCoord');se=t.nodes.new('ShaderNodeSeparateXYZ');cr=t.nodes.new('ShaderNodeValToRGB');t.links.new(tc.outputs['Generated'],se.inputs[0]);t.links.new(se.outputs[2],cr.inputs[0]);e=cr.color_ramp.elements;e[0].position=.0;e[0].color=(.85,.30,.09,1);e[1].position=.55;e[1].color=(.045,.06,.11,1);k=e.new(.10);k.color=(.55,.22,.12,1);k=e.new(.24);k.color=(.15,.12,.16,1)
    nz=t.nodes.new('ShaderNodeTexNoise');mp=t.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(2.2,2.2,11);t.links.new(tc.outputs['Generated'],mp.inputs[0]);t.links.new(mp.outputs[0],nz.inputs[0]);nz.inputs['Detail'].default_value=7;c2=t.nodes.new('ShaderNodeValToRGB');c2.color_ramp.elements[0].position=.46;c2.color_ramp.elements[1].position=.66;mx=t.nodes.new('ShaderNodeMixRGB');mx.inputs[2].default_value=(.05,.05,.07,1);t.links.new(c2.outputs[0],mx.inputs[0]);t.links.new(nz.outputs[0],c2.inputs[0]);t.links.new(cr.outputs[0],mx.inputs[1]);t.links.new(mx.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=.9
    li('AREA',26,(1,.88,.68),location=(-2.2,-.6,2.0),size=.5,rotation_euler=(math.radians(18),math.radians(-46),0));li('AREA',30,(1,.6,.35),location=(1.8,2.6,1.3),size=1,rotation_euler=(math.radians(-60),math.radians(28),0))
    lamp=M('la',(1,.86,.6),1,0,45);fer=M('fe',(.02,.02,.02),.5);bw=M('bw',(.75,.75,.72),.4)
    def cyl(a,b,r,m):
        a,b=Vector(a),Vector(b);bpy.ops.mesh.primitive_cylinder_add(vertices=12,radius=r,depth=(b-a).length,location=(a+b)/2);o=bpy.context.object;o.rotation_euler=(b-a).to_track_quat('Z','Y').to_euler();o.data.materials.append(m)
    cyl((-3.6,13,0),(-3.6,13,5.7),.05,fer)
    for i in(-1,1):
        for j in(0,1):
            bpy.ops.mesh.primitive_cube_add(size=1,location=(-3.6+i*.27,12.95,5.55+j*.33));o=bpy.context.object;o.scale=(.2,.05,.12);o.data.materials.append(lamp)
    for a,b in(((.9,7,0),(.9,7,1.75)),((5.5,7,0),(5.5,7,1.75)),((.9,7,1.75),(5.5,7,1.75))):cyl(a,b,.045,bw)
    net=M('ne',(.5,.5,.48),.8)
    for i in range(34):x=.9+i*.14;cyl((x,8.1,0),(x,7,1.75),.005,net)
    for i in range(14):z=i*.135;y=8.1-1.1*(z/1.75);cyl((.9,y,z),(5.5,y,z),.005,net)
    ar=M('ar',(.008,.010,.010),1)
    for i in range(70):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=R.uniform(.5,1.2),location=(R.uniform(-13,13),R.uniform(19,23),R.uniform(.1,1.0)));o=bpy.context.object;o.data.materials.append(ar)
        for q in o.data.vertices:q.co*=1+.35*noise.noise(q.co*4+Vector((i,0,0)))
    vise((.0,-1.32,.24),(0,1,.32));c.lens=38;c.dof.use_dof=True;c.dof.focus_distance=1.3;c.dof.aperture_fstop=2.8
r=sc.render;r.engine='CYCLES';r.resolution_x,r.resolution_y=W,H;cy=sc.cycles;cy.samples=SPP;cy.use_denoising=True;cy.max_bounces=6;sc.view_settings.look='AgX - Medium High Contrast'
SORTIE='/tmp/claude-0/s/685965535136/scratchpad/foot/'
def P(a,c,ru,me,em=0,co=0):
    b=a.node_tree.nodes['Principled BSDF'];[a.node_tree.links.remove(l) for l in list(b.inputs['Base Color'].links)]
    b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=ru;b.inputs['Metallic'].default_value=me;b.inputs['Emission Color'].default_value=(*c,1);b.inputs['Emission Strength'].default_value=em;b.inputs['Coat Weight'].default_value=co;b.inputs['Coat Roughness'].default_value=.05
def irise(a):
    t=a.node_tree;b=t.nodes['Principled BSDF'];n=t.nodes.new('ShaderNodeLayerWeight');n.inputs[0].default_value=.5;g=t.nodes.new('ShaderNodeTexCoord');x=t.nodes.new('ShaderNodeSeparateXYZ');m=t.nodes.new('ShaderNodeMath');m.operation='ADD';q=t.nodes.new('ShaderNodeMath');q.operation='MULTIPLY_ADD';q.inputs[1].default_value=.35;q.inputs[2].default_value=.45;r=t.nodes.new('ShaderNodeValToRGB')
    t.links.new(g.outputs['Normal'],x.inputs[0]);t.links.new(x.outputs[0],q.inputs[0]);t.links.new(q.outputs[0],m.inputs[0]);t.links.new(n.outputs['Facing'],m.inputs[1]);t.links.new(m.outputs[0],r.inputs[0]);e=r.color_ramp.elements;e[0].color=(.0,.55,.9,1);e[1].color=(1,.45,.05,1)
    for p,c in((.35,(.25,.1,.95,1)),(.6,(.95,.05,.55,1))):k=e.new(p);k.color=c
    t.links.new(r.outputs[0],b.inputs['Base Color']);b.inputs['Metallic'].default_value=.9;b.inputs['Roughness'].default_value=.18
STY={'blanc-or':None,
'noir-or':lambda:(P(cuir,(.012,.012,.014),.25,0,0,.6),P(or_,(1,.68,.18),.22,1),P(jo,(1,.66,.16),.3,1)),
'tout-or':lambda:(P(cuir,(1,.70,.20),.24,1),P(or_,(.02,.018,.015),.22,0,0,.8),P(jo,(.25,.13,.02),.5,.8)),
'chrome':lambda:(P(cuir,(.86,.88,.90),.1,1),P(or_,(.01,.01,.012),.2,0,0,.8),P(jo,(.05,.05,.05),.5,0)),
'classique':lambda:(P(cuir,(.85,.85,.83),.25,0,0,.5),P(or_,(.012,.012,.014),.25,0,0,.5),P(jo,(.08,.08,.08),.7,0)),
'irise':lambda:(P(or_,(.012,.012,.016),.2,0,0,.8),P(jo,(.02,.02,.03),.5,0),irise(cuir)),
'tout-noir':lambda:(P(cuir,(.012,.012,.014),.22,0,0,.8),P(or_,(.03,.03,.034),.45,0,0,.2),P(jo,(.55,.57,.6),.35,1)),
'soir-europe':lambda:(P(cuir,(.010,.016,.07),.2,.3,0,.8),P(or_,(.82,.86,.95),.16,1),P(jo,(.70,.78,.95),.3,1)),
'lave':lambda:(P(cuir,(.012,.011,.011),.4,0,0,.3),P(or_,(.025,.02,.018),.3,0,0,.5),P(jo,(1,.20,.01),.5,0,7))}
bo=[li('AREA',5,(1,1,1),location=(-.9,-.9,1.3),size=.8,rotation_euler=(math.radians(35),math.radians(-30),0)),li('AREA',3,(.8,.9,1),location=(1.1,.3,.9),size=.6,rotation_euler=(0,math.radians(52),0))]
soleil=[o for o in sc.objects if o.type=='LIGHT' and o.data.type=='SUN'];e0=[o.data.energy for o in soleil];b0=bg.inputs[1].default_value
for S in (sys.argv[5].split(',') if len(sys.argv)>5 else ['blanc-or']):
    for o in bo:o.hide_render=S=='blanc-or'
    nuit=S=='lave'
    for o,e in zip(soleil,e0):o.data.energy=e*(.16 if nuit else 1)
    bg.inputs[1].default_value=b0*(.25 if nuit else 1)
    for o in bo:o.data.energy=(4 if nuit else 9)
    if S=='soir-europe':
        for o,e in zip(soleil,e0):o.data.energy=e*.42;o.data.color=(.62,.76,1)
        bg.inputs[0].default_value=(.06,.12,.45,1);bg.inputs[1].default_value=.55
        for o in bo:o.data.energy=12;o.data.color=(.6,.75,1)
    if STY[S]:STY[S]()
    sc.view_settings.exposure=.3 if not SOIR else .5
    r.filepath=SORTIE+f'p-{KIND}'+('' if S=='blanc-or' else '-'+S)+'.png';bpy.ops.render.render(write_still=True);print('OK',S,flush=True)
