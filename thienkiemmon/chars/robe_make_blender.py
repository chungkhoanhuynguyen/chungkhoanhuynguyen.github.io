import bpy,sys,math,bmesh
from mathutils import Vector
src,out=sys.argv[-2],sys.argv[-1]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=src)
arm=[o for o in bpy.data.objects if o.type=='ARMATURE'][0]
B={b.name:(arm.matrix_world@b.head_local) for b in arm.data.bones}
def bone(n,side=''):return B['J_Bip_'+side+'_'+n] if side else B['J_Bip_C_'+n]
sh=bone('UpperArm','R').x; neckz=bone('Neck').z; hipz=bone('Hips').z
# ---- thân + váy: các vòng elip (z, nửa rộng x, nửa sâu y)
prof=[(neckz-.02,.085,.085),(neckz-.06,.16,.13),(1.40,.225,.155),(1.32,.215,.165),(1.26,.207,.16),(1.2,.2,.155),(1.1,.185,.145),(hipz+.035,.2,.148),(hipz-.015,.206,.152),(.9,.23,.18),(.75,.26,.21),(.6,.29,.23),(.45,.32,.25),(.3,.35,.26),(.22,.365,.265),(.15,.38,.27),(.1,.39,.275),(.06,.4,.28)]
N=40
verts=[];faces=[];cols=[]
BASE=(0.8,0.8,0.8);GOLD=(0.62,0.38,0.08);GOLD2=(0.36,0.17,0.05);TRIM=(0.32,0.12,0.1);BELT=(0.55,0.38,0.16);INNER=(0.95,0.93,0.86)
def ring(z,a,b,ofs=0):
    r=[]
    for i in range(N):
        t=i/N*2*math.pi;r.append(Vector((math.sin(t)*a,-math.cos(t)*b+ofs,z)))
    return r
rings=[ring(z,a,b) for z,a,b in prof]
for k,rg in enumerate(rings):
    z=prof[k][0]
    for i,v in enumerate(rg):
        verts.append(v)
        t=i/N  # 0=trước giữa
        # vạt áo chéo: dải viền chéo từ cổ trái xuống hông phải
        col=BASE
        tt=t-0.5  # 0=trước (+y)
        if hipz-.02<z<hipz+.04: col=BELT
        elif k==len(rings)-1: col=TRIM
        elif .09<z<.23: col=GOLD if (i%4<2)==(z>.13 and z<.2) else GOLD2
        elif k<=1: col=TRIM
        elif z>hipz+.04:
            # cổ giao lĩnh: vạt phải đè trái, viền chéo từ cổ trái-trước xuống nách phải
            d=min(1,(neckz-.06-z)/(neckz-.06-1.2)) if z<neckz-.06 else 0
            c=-0.02+d*0.2
            if abs(tt-c)<0.026: col=TRIM
            elif abs(tt-c)<0.04: col=GOLD
            elif tt<c and tt>-0.06 and z>1.3: col=INNER
        elif z<hipz-.02 and abs(tt-0.2)<0.015 and z>.23: col=TRIM  # mép vạt trước
        cols.append(col)
for k in range(len(rings)-1):
    for i in range(N):
        a=k*N+i;b=k*N+(i+1)%N;c=(k+1)*N+(i+1)%N;d=(k+1)*N+i
        faces.append((a,d,c,b))
# ---- tay áo rộng: dọc trục x từ vai tới cổ tay, mép dưới rủ xuống
def sleeve(side):
    s=1 if side=='R' else -1
    ua=bone('UpperArm',side);hand=bone('Hand',side)
    M=10;n0=len(verts);S=[]
    for j in range(M+1):
        u=j/M;x=ua.x+(hand.x-ua.x)*u*0.97;zc=ua.z
        ry=.075+.055*u;rz_up=.075+.03*u;rz_dn=.08+.22*u**1.3
        for i in range(16):
            t=i/16*2*math.pi;cy=math.cos(t);cz=math.sin(t)
            fo=1+.07*u*math.sin(t*5);z=zc+(cz*rz_up if cz>0 else cz*rz_dn)*fo;y=ua.y+cy*ry*fo
            verts.append(Vector((x,y,z)));cols.append(TRIM if j==M else GOLD if j==M-1 else BASE)
    for j in range(M):
        for i in range(16):
            a=n0+j*16+i;b=n0+j*16+(i+1)%16;c=n0+(j+1)*16+(i+1)%16;d=n0+(j+1)*16+i
            faces.append((a,b,c,d) if s>0 else (a,d,c,b))
    return n0
sR=sleeve('R');sL=sleeve('L')
sash=[]
for xo,ln in [(-.045,.42),(.035,.34)]:
    n0=len(verts)
    for j in range(7):
        u=j/6;z=hipz-.02-ln*u;yb=.162+.02*u+(.03*u if z<.9 else 0)
        w=.022+.006*u
        for xs in (-w,w):verts.append(Vector((xo+xs,yb,z)));cols.append(GOLD if j==6 else BELT)
    for j in range(6):faces.append((n0+j*2,n0+j*2+2,n0+j*2+3,n0+j*2+1))
    sash.append(n0)
me=bpy.data.meshes.new('Robe');me.from_pydata([tuple(v) for v in verts],[],faces);me.update()
for p in me.polygons:p.use_smooth=True
ob=bpy.data.objects.new('Robe',me);bpy.context.collection.objects.link(ob)
# màu đỉnh
ca=me.color_attributes.new('Col','FLOAT_COLOR','POINT')
for i,c in enumerate(cols):ca.data[i].color=(c[0],c[1],c[2],1)
# ---- trọng số tay
def W(name):return ob.vertex_groups.get(name) or ob.vertex_groups.new(name=name)
def add(vi,name,w):
    if w>0.001:W(name).add([vi],w,'REPLACE')
nb=len(rings)*N
for n0 in sash:
    for vi in range(n0,n0+14):add(vi,'J_Bip_C_Hips',1)
for vi in range(nb):
    v=verts[vi];z=v.z
    if z>=hipz:
        # thân: chia theo độ cao
        ch=[('J_Bip_C_Hips',hipz),('J_Bip_C_Spine',bone('Spine').z),('J_Bip_C_Chest',bone('Chest').z),('J_Bip_C_UpperChest',bone('UpperChest').z),('J_Bip_C_Neck',neckz)]
        for i2 in range(len(ch)-1):
            if ch[i2][1]<=z<ch[i2+1][1] or (i2==len(ch)-2 and z>=ch[i2+1][1]):
                f=min(1,max(0,(z-ch[i2][1])/(ch[i2+1][1]-ch[i2][1])));
                if i2==len(ch)-2 and z>=ch[i2+1][1]: add(vi,'J_Bip_C_UpperChest',.6);add(vi,'J_Bip_C_Neck',.4)
                else: add(vi,ch[i2][0],1-f);add(vi,ch[i2+1][0],f)
                break
        if z>1.36 and abs(v.x)>.13:
            sd='R' if v.x>0 else 'L';k=min(1,(abs(v.x)-.13)/.08)
            add(vi,'J_Bip_'+sd+'_Shoulder',.5*k)
    else:
        # váy: phần lớn theo hông, bên trái/phải theo đùi một ít — không xẻ, chân không lòi
        sr=min(1,max(0,.5+v.x/.14));drop=min(1,(hipz-z)/(hipz-.1))
        k=.85*min(1,drop*1.6);lo=(.2+.25*min(1,(.62-z)/.4)) if z<.62 else 0
        add(vi,'J_Bip_C_Hips',1-k)
        for sd,w in (('R',sr),('L',1-sr)):
            add(vi,'J_Bip_'+sd+'_UpperLeg',k*w*(1-lo))
            if lo: add(vi,'J_Bip_'+sd+'_LowerLeg',k*w*lo)
for n0,sd in [(sR,'R'),(sL,'L')]:
    ua=bone('UpperArm',sd).x;la=bone('LowerArm',sd).x;hd=bone('Hand',sd).x
    for j in range(11):
        for i in range(16):
            vi=n0+j*16+i;x=abs(verts[vi].x)
            if x<abs(la):f=(x-abs(ua))/(abs(la)-abs(ua));add(vi,'J_Bip_'+sd+'_UpperArm',1-max(0,f-.7)/.3*.5 if f>.7 else 1);add(vi,'J_Bip_'+sd+'_LowerArm',max(0,f-.7)/.3*.5 if f>.7 else 0)
            else:
                f=(x-abs(la))/(abs(hd)-abs(la));add(vi,'J_Bip_'+sd+'_LowerArm',1-.3*f);add(vi,'J_Bip_'+sd+'_Hand',.3*f)
mod=ob.modifiers.new('Arm','ARMATURE');mod.object=arm;ob.parent=arm
# làm mượt
bpy.context.view_layer.objects.active=ob
# chỉ giữ armature + robe
for o in list(bpy.data.objects):
    if o not in (arm,ob):bpy.data.objects.remove(o,do_unlink=True)
mat=bpy.data.materials.new('RobeMat');ob.data.materials.append(mat)
bpy.ops.object.select_all(action='SELECT')
bpy.ops.export_scene.gltf(filepath=out,export_format='GLB',use_selection=True,export_animations=False,export_skins=True,export_vertex_color='ACTIVE',export_apply=False)
print('VERTS',len(verts),'FACES',len(faces))
