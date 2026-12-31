import bpy,sys,math,random
from mathutils import Vector,noise
W,H,SPP,OUT,MODE=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4],sys.argv[5]  # MODE nuit|eclair
random.seed(4)
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
def mat(n,c,r=.6,m=0,em=None,es=0,noise_s=None,c2=None,bump=0,stretch=(1,1,1),coord='Object'):
    M=bpy.data.materials.new(n);M.use_nodes=True;t=M.node_tree;b=t.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=m
    if em:b.inputs['Emission Color'].default_value=(*em,1);b.inputs['Emission Strength'].default_value=es
    if noise_s:
        tc=t.nodes.new('ShaderNodeTexCoord');mp=t.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=stretch
        nz=t.nodes.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=noise_s;nz.inputs['Detail'].default_value=8
        cr=t.nodes.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].position=.35;cr.color_ramp.elements[1].position=.68
        cr.color_ramp.elements[0].color=(*c,1);cr.color_ramp.elements[1].color=(*(c2 or c),1)
        L=t.links.new;L(tc.outputs[coord],mp.inputs[0]);L(mp.outputs[0],nz.inputs[0]);L(nz.outputs[0],cr.inputs[0]);L(cr.outputs[0],b.inputs['Base Color'])
        if bump:
            bp=t.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=bump;bp.inputs['Distance'].default_value=.05;L(nz.outputs[0],bp.inputs['Height']);L(bp.outputs[0],b.inputs['Normal'])
    return M
def mesh(n,v,f,m,loc=(0,0,0),smooth=False):
    me=bpy.data.meshes.new(n);me.from_pydata(v,[],f);me.update();o=bpy.data.objects.new(n,me);o.location=loc;sc.collection.objects.link(o);me.materials.append(m)
    if smooth:
        for p in me.polygons:p.use_smooth=True
    return o
def box(x0,x1,y0,y1,z0,z1,m,n='b',rot=None):
    cx,cy,cz=(x0+x1)/2,(y0+y1)/2,(z0+z1)/2;a,b,c=(x1-x0)/2,(y1-y0)/2,(z1-z0)/2
    v=[(sx*a,sy*b,sz*c) for sx in(-1,1) for sy in(-1,1) for sz in(-1,1)]
    o=mesh(n,v,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m,(cx,cy,cz))
    if rot:o.rotation_euler=rot
    mo=o.modifiers.new('b','BEVEL');mo.width=min(.012,a/3,b/3,c/3);mo.segments=2;return o
wood=mat('wood',(.055,.028,.014),.55,0,None,0,3,(.16,.085,.042),.5,(.6,8,8))
dark=mat('dark',(.03,.017,.01),.5,0,None,0,4,(.075,.042,.024),.4,(8,8,.6))
tin=mat('tin',(.16,.17,.18),.28,.85,None,0,1.6,(.26,.13,.075),.15,(1,1,1))
earth=mat('earth',(.006,.008,.005),.75,0,None,0,1.3,(.03,.032,.016),.6)
leaf=mat('leaf',(.008,.022,.012),.55,0,None,0,2,(.02,.05,.022));grass=mat('grass',(.012,.028,.01),.45,0,None,0,1,(.04,.06,.02))
bark=mat('bark',(.03,.02,.014),.9);stone=mat('stone',(.05,.05,.052),.4,0,None,0,5,(.13,.13,.13),.5)
curtain=mat('cur',(.5,.3,.16),.9);glow=mat('glow',(1,.6,.25),1,0,(1,.42,.12),2.6);lampm=mat('lamp',(1,.7,.3),1,0,(1,.5,.17),60)
water=mat('water',(.004,.006,.008),.03);iron=mat('iron',(.02,.02,.02),.4,.8)
# sol avec chemin et flaques
def gz(x,y):
    p=math.exp(-((x-1.0-.35*math.sin(y*.5))/1.25)**2) if y<0 else 0
    return .10*noise.noise((x*.5,y*.5,0))+.035*noise.noise((x*2.3,y*2.3,3))-.13*p+max(0,(y-9)*.05)+max(0,abs(x)-9)*.04
N=260;v=[];f=[]
for j in range(N):
    for i in range(N):
        x=-26+52*i/(N-1);y=-10+45*j/(N-1);v.append((x,y,gz(x,y)))
for j in range(N-1):
    for i in range(N-1):a=j*N+i;f.append((a,a+1,a+N+1,a+N))
mesh('sol',v,f,earth,smooth=True)
mesh('eau',[(-26,-10,-.062),(26,-10,-.062),(26,2,-.062),(-26,2,-.062)],[(0,1,2,3)],water)
# cabane : facade y=0, x -2.7..2.7, profondeur 5
X=2.7;Z0=.42;Zw=2.75
n=13;hh=(Zw-Z0)/n
wins=[(-2.0,-.75,1.15,2.2),(1.45,2.35,1.15,2.2)];door=(-.15,.85,Z0,2.38)
for k in range(n):
    z=Z0+k*hh;segs=[(-X,X)]
    for (a,b,c,d) in wins+[door]:
        if z+hh>c+.02 and z<d-.02:
            ns=[]
            for s0,s1 in segs:
                if a>s0 and b<s1:ns+=[(s0,a),(b,s1)]
                else:ns.append((s0,s1))
            segs=ns
    for s0,s1 in segs:box(s0,s1,-.04+random.uniform(-.006,.006),.08,z+.006,z+hh-.004,wood)
    for sx in(-X,X):box(sx-.06,sx+.06,.0,5,z+.006,z+hh-.004,wood)
box(-X,X,4.9,5,Z0,Zw,wood)
for (a,b,c,d) in [(-X,-2.03,Z0,Zw),(-.72,-.12,Z0,Zw),(.82,1.42,Z0,Zw),(2.38,X,Z0,Zw),(-2.03,-.72,Z0,1.12),(-2.03,-.72,2.23,Zw),(1.42,2.38,Z0,1.12),(1.42,2.38,2.23,Zw),(-.15,.85,2.35,Zw)]:box(a,b,.085,.11,c,d,dark)
# pignon : toit pente vers l'avant et l'arriere, faite parallele a x
def roof(y0,z0,y1,z1,xa,xb):
    v=[];f=[];n=int((xb-xa)/.02);r=24
    for j in range(r+1):
        for i in range(n+1):
            x=xa+(xb-xa)*i/n;t=j/r;v.append((x,y0+(y1-y0)*t,z0+(z1-z0)*t+.028*math.sin(x*2*math.pi/.17)+.006*noise.noise((x*2,t*5,1))))
    for j in range(r):
        for i in range(n):a=j*(n+1)+i;f.append((a,a+1,a+n+2,a+n+1))
    o=mesh('toit',v,f,tin,smooth=True);s=o.modifiers.new('s','SOLIDIFY');s.thickness=.012
roof(-2.05,2.42,2.4,4.55,-3.15,3.15);roof(5.6,2.9,2.4,4.55,-3.15,3.15)
box(-3.1,3.1,-2.02,-1.92,2.26,2.40,dark)
for sx in(-X,X):
    mesh('pig',[(sx,0,Zw),(sx,5,Zw),(sx,2.4,4.45),(sx,0,3.35)],[(0,1,2,3)],wood)
mesh('pigf',[(-X,.02,Zw-.02),(X,.02,Zw-.02),(X,.02,3.3),(-X,.02,3.3)],[(0,1,2,3)],wood)
# terrasse
for i in range(15):box(-3,3,-1.95+i*.13,-1.95+i*.13+.12,.34,.40,wood)
for x in(-2.9,-1.0,1.65,2.9):box(x-.06,x+.06,-1.92,-1.80,-.1,2.3,dark)
for a,b in((-2.9,-1.0),(1.65,2.9)):
    box(a,b,-1.89,-1.83,1.18,1.25,dark);box(a,b,-1.88,-1.84,.52,.58,dark)
    m=int((b-a)/.16)
    for i in range(1,m):x=a+(b-a)*i/m;box(x-.017,x+.017,-1.877,-1.843,.56,1.2,dark)
for i in range(3):box(-.5,1.2,-2.25-i*.28,-1.95-i*.28,-.1,.29-i*.12,stone)
# fenetres et porte
for a,b,c,d in wins:
    mesh('g',[(a,.5,c-.3),(b,.5,c-.3),(b,.5,d+.2),(a,.5,d+.2)],[(0,1,2,3)],glow)
    for q in((a-.07,a,c-.07,d+.07),(b,b+.07,c-.07,d+.07),(a,b,c-.07,c),(a,b,d,d+.07)):box(q[0],q[1],-.09,.02,q[2],q[3],dark)
    box((a+b)/2-.018,(a+b)/2+.018,-.05,-.01,c,d,dark);box(a,b,-.05,-.01,(c+d)/2-.018,(c+d)/2+.018,dark)
    for s in(0,1):
        w=(b-a)*.24;x0=a if s==0 else b-w;vv=[];ff=[]
        for i in range(25):
            x=x0+w*i/24;y=.12+.025*math.sin(i*1.5);vv+=[(x,y,c),(x,y,d)]
        for i in range(24):ff.append((2*i,2*i+2,2*i+3,2*i+1))
        mesh('cu',vv,ff,curtain,smooth=True)
box(door[0],door[1],-.02,.03,door[2],door[3],dark)
for i in range(1,6):x=door[0]+i/6;box(x-.006,x+.006,-.03,-.015,door[2],door[3],iron)
box(.7,.74,-.08,-.02,1.3,1.42,iron)
# lanterne, banc, buches, cheminee
def L(loc,e,col,rad=.08,ty='POINT'):
    l=bpy.data.lights.new('l',ty);l.energy=e;l.color=col;l.shadow_soft_size=rad;o=bpy.data.objects.new('l',l);o.location=loc;sc.collection.objects.link(o);o.visible_glossy=(ty=='SUN');return o
box(1.06,1.18,-.21,-.09,1.88,2.06,lampm);box(1.04,1.2,-.23,-.07,2.06,2.09,iron);box(1.04,1.2,-.23,-.07,1.85,1.88,iron)
L((1.12,-.35,1.97),55,(1,.5,.2));L((-1.37,-.35,1.7),42,(1,.5,.2),.4);L((1.9,-.35,1.7),30,(1,.5,.2),.4)
box(-2.2,-.7,-.75,-.35,.82,.87,wood);box(-2.15,-2.05,-.72,-.38,.4,.82,dark);box(-.85,-.75,-.72,-.38,.4,.82,dark)
for r in range(4):
    for i in range(6-r):
        bpy.ops.mesh.primitive_cylinder_add(vertices=14,radius=.075,depth=.42,location=(1.85+i*.152+r*.076,-.35,.48+r*.132),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(bark if (i+r)%3 else wood)
box(1.5,2.1,3.0,3.6,3.3,5.35,stone);box(1.43,2.17,2.93,3.67,5.35,5.45,stone)
# sapins : branches retombantes couvertes d'aiguilles
def sapin(seed,h):
    R=random.Random(seed);v=[];f=[]
    nb=int(h*30)
    for i in range(nb):
        t=(i/nb)**.9;z=h*(.12+.88*t);ln=(1-t)**.85*h*.23*R.uniform(.75,1.15)+.1;a=i*2.4+R.random()*.5
        d=Vector((math.cos(a),math.sin(a),0));side=Vector((-d.y,d.x,0));st=max(4,int(ln/.09))
        for s in range(st):
            u=s/st;p=d*ln*u+Vector((0,0,z-ln*.42*u*u+ .05*u))
            nl=.30*(1-u*.55)*min(1,ln)
            for sg in(-1,1):
                for _ in range(5):
                    q=p+d*R.uniform(0,.1);tip=q+side*sg*nl*R.uniform(.6,1.1)+d*nl*R.uniform(.3,.8)+Vector((0,0,-nl*R.uniform(.1,.55)))
                    w=d*.022;b=len(v);v+=[tuple(q-w),tuple(q+w),tuple(tip)];f.append((b,b+1,b+2))
    me=bpy.data.meshes.new('s');me.from_pydata(v,[],f);me.materials.append(leaf);return me
T=[(sapin(i,h),h) for i,h in enumerate((7,8.5,10,11.5))]
tm=bpy.data.meshes.new('t');k=8
tm.from_pydata([(math.cos(i*6.283/k)*r,math.sin(i*6.283/k)*r,z) for z,r in((-.3,.14),(9,.02)) for i in range(k)],[],[(i,(i+1)%k,k+(i+1)%k,k+i) for i in range(k)]);tm.materials.append(bark)
pts=[(-5.2,1.5),(5.4,2.2),(-7.6,-1.2),(8.0,-.6),(-4.4,6.5),(4.6,7)]
tr=0
while len(pts)<95 and tr<9000:
    tr+=1;x=random.uniform(-24,24);y=random.uniform(1,30)
    if abs(x)<4.4 and y<7.5 or abs(x)>5+ (y+8)*.95:continue
    if all((x-a)**2+(y-b)**2>(1.5+y*.03)**2 for a,b in pts):pts.append((x,y))
for i,(x,y) in enumerate(pts):
    me,h=T[i%4];s=random.uniform(.8,1.2);z=gz(x,y)
    for m in(me,tm):
        o=bpy.data.objects.new('s',m);o.location=(x,y,z);o.scale=(s,s,s*(1 if m is me else h/9));o.rotation_euler=(random.uniform(-.03,.03),random.uniform(-.03,.03),random.random()*6.3);sc.collection.objects.link(o)
# herbes
tuf=[]
for s in range(5):
    v=[];f=[]
    for _ in range(38):
        a=random.random()*6.28;r=random.random()*.12;x,y=math.cos(a)*r,math.sin(a)*r;l=random.uniform(.1,.32);b=random.random()*6.28;k=random.uniform(.3,.9)*l
        d=(math.cos(b),math.sin(b));w=.006;i=len(v)
        v+=[(x-d[1]*w,y+d[0]*w,0),(x+d[1]*w,y-d[0]*w,0),(x+d[0]*k*.4+d[1]*w*.7,y+d[1]*k*.4-d[0]*w*.7,l*.65),(x+d[0]*k*.4-d[1]*w*.7,y+d[1]*k*.4+d[0]*w*.7,l*.65),(x+d[0]*k,y+d[1]*k,l*.85)]
        f+=[(i,i+1,i+2,i+3),(i+3,i+2,i+4)]
    me=bpy.data.meshes.new('h');me.from_pydata(v,[],f);me.materials.append(grass);tuf.append(me)
for _ in range(5200):
    y=-8.2+random.random()**1.4*13;x=random.uniform(-11,11);z=gz(x,y)
    if z<-.05 or (y<-1.9 and abs(x-1.0-.35*math.sin(y*.5))<1.0) or (abs(x)<3.05 and y>-2.0) or (-.6<x<1.3 and y>-3):continue
    o=bpy.data.objects.new('h',random.choice(tuf));o.location=(x,y,z-.01);s=random.uniform(.5,1.25);o.scale=(s,s,s);o.rotation_euler[2]=random.random()*6.3;sc.collection.objects.link(o)
for _ in range(60):
    x=random.uniform(-7,8);y=random.uniform(-7.5,-2.3);bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=random.uniform(.03,.11),location=(x,y,gz(x,y)));o=bpy.context.object;o.scale[2]=.55;o.data.materials.append(stone)
# brume + ciel
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;bg=w.node_tree.nodes['Background']
ec=MODE=='eclair'
bg.inputs[0].default_value=(.10,.19,.34,1) if not ec else (.55,.68,1,1);bg.inputs[1].default_value=.2 if not ec else .9
vb=box(-40,40,-3.2,45,-1,22,None or mat('v',(1,1,1)),'brume');vb.modifiers.clear();m=vb.data.materials[0];t=m.node_tree;t.nodes.clear();ou=t.nodes.new('ShaderNodeOutputMaterial');vs=t.nodes.new('ShaderNodeVolumeScatter');vs.inputs['Density'].default_value=.022;vs.inputs['Color'].default_value=(.75,.87,1,1);t.links.new(vs.outputs[0],ou.inputs['Volume'])
s=L((-9,16,14),0,(.5,.68,1),.3,'SUN');s.data.energy=.2 if not ec else 5;s.data.angle=.2;s.rotation_euler=(math.radians(-48),math.radians(-24),0)
c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);sc.collection.objects.link(co);sc.camera=co
vert=H>W
co.location=(-1.9,-9.2,1.75) if not vert else (-1.0,-8.6,1.45);tg=Vector((.25,0,1.85) if not vert else (.1,0,2.1));co.rotation_euler=(tg-co.location).to_track_quat('-Z','Y').to_euler();c.sensor_fit='HORIZONTAL';c.lens=28 if not vert else 33
r=sc.render;r.engine='CYCLES';r.resolution_x=W;r.resolution_y=H;r.filepath=OUT;r.image_settings.file_format='PNG';r.image_settings.color_depth='16'
cy=sc.cycles;cy.device='CPU';cy.samples=SPP;cy.use_adaptive_sampling=True;cy.adaptive_threshold=.03;cy.use_denoising=True;cy.denoiser='OPENIMAGEDENOISE';cy.max_bounces=6;cy.volume_bounces=1;cy.volume_step_rate=4
sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=.75
bpy.ops.render.render(write_still=True)
